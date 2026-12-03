#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('lab12/Sprawozdanie_Cwiczenie_12.md', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace old intro in MD
idx1 = text.find("## 1. Wstęp teoretyczny")
idx2 = text.find("## 2. Zadanie 1:")

if idx1 != -1 and idx2 != -1:
    new_intro = """## 1. Wstęp

Celem i założeniem ćwiczenia jest zapoznanie się z dedykowanymi metodami oraz narzędziami komputerowo wspomaganego projektowania (CAD) automatów cyfrowych. W ramach ćwiczenia zrealizowano trzy główne zadania projektowe: minimalizację słabo określonej funkcji logicznej wielu zmiennych, syntezę układów kombinacyjnych na bazie komutatorów oraz zaprojektowanie struktury licznika szeregowo-równoległego spełniającego wymagane warunki realizowalności.

Wszystkie zadania zrealizowano przy pomocy pakietu programów dydaktycznych:
* **KazKania (Kazakow)** - minimalizacja funkcji logicznej wielu zmiennych ze stanami nieokreślonymi metodą Kazakova.
* **DMUX-MUX** - synteza struktur logicznych na komutatorach (multiplekserach i demultiplekserach) z optymalizacją macierzową permutacji zmiennych adresowych.
* **SP-Counters (Liczniki)** - projektowanie struktury licznika szeregowo-równoległego na przerzutnikach synchronicznych typu D z wyznaczeniem funkcji sygnałów zegarowych i wzbudzeń.

---

"""
    text = text[:idx1] + new_intro + text[idx2:]
    text = text.replace('—', '-').replace('–', '-')
    with open('lab12/Sprawozdanie_Cwiczenie_12.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print("MD synchronized.")
