"""Alokator gniazd bananowych i trasownik przewodów (z automatycznym daisy-chainingiem)."""

from __future__ import annotations

import math
from typing import Dict, List, Optional, Set, Tuple

from .board import Board
from .schema import CircuitSpec, ComponentInstance, NetSpec, PinSpec, WireSegment


class RoutingError(Exception):
    """Bazowy błąd trasowania połączeń na panelach."""


class ShortCircuitError(RoutingError):
    """Wykryto zwarcie dwóch wyjść/źródeł na jednym wejściu."""


class SocketCapacityError(RoutingError):
    """Przekroczono fizyczną liczbę dostępnych gniazd bananowych."""


# Semantyczna paleta przewodów zgodna z estetyką laboratorium
AUTO_PALETTE = [
    "#e07a24",  # pomarańczowy
    "#16a085",  # morski / turkusowy
    "#8e44ad",  # fioletowy
    "#27ae60",  # zielony
    "#d4ac0d",  # złoto-żółty
    "#c0392b",  # ceglasty czerwony
    "#2980b9",  # chabrowy
    "#e84393",  # magentowy
]


def _pick_net_color(net: NetSpec, driver_comp: ComponentInstance, idx: int) -> str:
    if net.color:
        return net.color
    lname = net.name.lower()
    if driver_comp.kind == "PWR":
        pin = driver_comp.get_pin("OUT")
        return "#7f8c8d" if pin.constant_val == 0 else "#b91c1c"
    if any(tok in lname for tok in ("gnd", "0v", "masa")):
        return "#7f8c8d"
    if driver_comp.kind == "SWITCH":
        if driver_comp.slot == 1:
            return "#d94e3b"
        if driver_comp.slot == 2:
            return "#2e86de"
        if driver_comp.slot == 3:
            return "#16a085"
    if "out" in (net.stage or "").lower() or lname.startswith("out_") or lname in ("p1", "p2", "p", "l", "h"):
        return "#f1f5f9"
    return AUTO_PALETTE[idx % len(AUTO_PALETTE)]


def _infer_stage(net: NetSpec, driver_comp: ComponentInstance, sink_comps: List[ComponentInstance]) -> str:
    if net.stage:
        return net.stage
    if driver_comp.kind == "PWR":
        return "zasilanie"
    if driver_comp.kind in ("SWITCH", "CLOCK"):
        return "wejscia"
    if any(c.kind == "NOT" and c.panel_id.startswith("36W") and len(sink_comps) == 1 for c in sink_comps):
        # Heurystyka dla końcowych inwerterów
        pass
    return "logika"


def route_circuit(board: Board, circuit: CircuitSpec) -> List[WireSegment]:
    """Waliduje sieci i przydziela fizyczne gniazda bananowe (w tym daisy-chain przy fan-out > 2)."""
    free_sockets: Dict[str, List[int]] = {}
    pin_lookup: Dict[str, Tuple[ComponentInstance, PinSpec]] = {}

    for comp, pin in board.all_pins():
        fid = pin.full_id(comp.id)
        free_sockets[fid] = list(range(len(pin.sockets)))
        pin_lookup[fid] = (comp, pin)

    seen_sinks: Dict[str, str] = {}
    wires: List[WireSegment] = []
    wire_counter = 1

    for net_idx, net in enumerate(circuit.nets):
        if not net.sinks:
            continue

        drv_comp, drv_pin = board.resolve_endpoint(net.driver)
        if drv_pin.direction == "in":
            raise RoutingError(
                f"Sieć '{net.name}': źródło '{net.driver}' jest pinem wejściowym zamiast wyjściowego."
            )
        drv_fid = drv_pin.full_id(drv_comp.id)

        resolved_sinks: List[Tuple[ComponentInstance, PinSpec, str]] = []
        for sref in net.sinks:
            s_comp, s_pin = board.resolve_endpoint(sref)
            if s_pin.direction != "in":
                raise RoutingError(
                    f"Sieć '{net.name}': odbiornik '{sref}' nie jest pinem wejściowym."
                )
            s_fid = s_pin.full_id(s_comp.id)
            if s_fid in seen_sinks:
                raise ShortCircuitError(
                    f"Zwarcie na wejściu '{s_fid}': zasilane przez sieć '{seen_sinks[s_fid]}' "
                    f"oraz '{net.name}'."
                )
            seen_sinks[s_fid] = net.name
            resolved_sinks.append((s_comp, s_pin, s_fid))

        color = _pick_net_color(net, drv_comp, net_idx)
        stage = _infer_stage(net, drv_comp, [x[0] for x in resolved_sinks])

        # Zachłanne budowanie drzewa rozpinającego szanującego limit gniazd na pinie
        frontier: List[str] = [drv_fid] if free_sockets[drv_fid] else []
        remaining: Set[str] = {s_fid for _, _, s_fid in resolved_sinks}

        while remaining:
            if not frontier:
                raise SocketCapacityError(
                    f"Brak wolnych gniazd do poprowadzenia sieci '{net.name}' "
                    f"(pozostałe wejścia: {sorted(remaining)})."
                )

            best_score = float("inf")
            best_pair: Optional[Tuple[str, int, str, int, float]] = None

            for u_fid in frontier:
                if not free_sockets[u_fid]:
                    continue
                _, u_pin = pin_lookup[u_fid]
                for v_fid in sorted(remaining):
                    if not free_sockets[v_fid]:
                        continue
                    _, v_pin = pin_lookup[v_fid]
                    for su in free_sockets[u_fid]:
                        xy_u = u_pin.sockets[su]
                        for sv in free_sockets[v_fid]:
                            xy_v = v_pin.sockets[sv]
                            dist = math.hypot(xy_v[0] - xy_u[0], xy_v[1] - xy_u[1])
                            # Drobna preferencja dla bezpośredniego rozgałęzienia z drivera, gdy blisko
                            score = dist - (8.0 if u_fid == drv_fid else 0.0)
                            if score < best_score:
                                best_score = score
                                best_pair = (u_fid, su, v_fid, sv, dist)

            if best_pair is None:
                raise SocketCapacityError(
                    f"Brak osiągalnej pary gniazd dla sieci '{net.name}'."
                )

            u_fid, su, v_fid, sv, dist = best_pair
            free_sockets[u_fid].remove(su)
            free_sockets[v_fid].remove(sv)
            if not free_sockets[u_fid]:
                frontier.remove(u_fid)
            remaining.remove(v_fid)
            if free_sockets[v_fid]:
                frontier.append(v_fid)

            u_comp, u_pin = pin_lookup[u_fid]
            v_comp, v_pin = pin_lookup[v_fid]
            xy_u = u_pin.sockets[su]
            xy_v = v_pin.sockets[sv]

            # Zwis dopasowany do odległości + niewielkie przesunięcie zapobiegające nakładaniu kabli
            dx = abs(xy_v[0] - xy_u[0])
            dy = abs(xy_v[1] - xy_u[1])
            base_sag = min(92.0, max(18.0, 0.19 * dist + 0.06 * dx))
            if dx < 28.0 and dy > 10.0:
                # Krótkie połączenie pionowe (np. zwora masy na tym samym panelu) — lekki łuk w lewo
                base_sag = min(22.0, 0.25 * dy)
            stagger = ((wire_counter % 5) - 2) * 3.5

            wires.append(
                WireSegment(
                    index=wire_counter,
                    net_name=net.name,
                    color=color,
                    from_pin=u_fid,
                    from_socket_idx=su,
                    from_xy=xy_u,
                    to_pin=v_fid,
                    to_socket_idx=sv,
                    to_xy=xy_v,
                    sag=round(base_sag + stagger, 1),
                    stage=stage,
                    human_from=f"{board.describe_pin(u_comp, u_pin)} (gniazdo {su+1})",
                    human_to=f"{board.describe_pin(v_comp, v_pin)} (gniazdo {sv+1})",
                )
            )
            wire_counter += 1

    return wires
