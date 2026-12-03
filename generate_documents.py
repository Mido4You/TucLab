import os
import itertools

# Read SVGs
svgs = {}
for i in range(1, 9):
    with open(f'lab1/schematy/zad{i}.svg', 'r', encoding='utf-8') as f:
        svgs[i] = f.read()

# Helper to format K-map
def make_kmap_html(val_dict, row_vars=("A1", "A0"), col_vars=("B1", "B0")):
    # gray order: 00, 01, 11, 10
    gray = [(0,0), (0,1), (1,1), (1,0)]
    gray_labels = ["00", "01", "11", "10"]
    html = f'''<table class="kmap">
    <thead>
      <tr>
        <th class="kmap-corner">{row_vars[0]}{row_vars[1]} \\ {col_vars[0]}{col_vars[1]}</th>
        <th>00</th><th>01</th><th>11</th><th>10</th>
      </tr>
    </thead>
    <tbody>'''
    for r_idx, (r1, r0) in enumerate(gray):
        html += f'<tr><th>{gray_labels[r_idx]}</th>'
        for c_idx, (c1, c0) in enumerate(gray):
            m = (r1<<3) | (r0<<2) | (c1<<1) | c0
            val = val_dict.get(m, '0')
            cls = "cell-one" if val == '1' else ("cell-dc" if val in ['X', 'x', '-'] else "cell-zero")
            html += f'<td class="{cls}"><strong>{val}</strong><span class="m-idx">m{m}</span></td>'
        html += '</tr>'
    html += '</tbody></table>'
    return html

def make_kmap_md(val_dict, row_vars=("A1", "A0"), col_vars=("B1", "B0")):
    gray = [(0,0), (0,1), (1,1), (1,0)]
    gray_labels = ["00", "01", "11", "10"]
    md = f'| {row_vars[0]}{row_vars[1]} \\ {col_vars[0]}{col_vars[1]} | 00 | 01 | 11 | 10 |\n'
    md += '| :---: | :---: | :---: | :---: | :---: |\n'
    for r_idx, (r1, r0) in enumerate(gray):
        row_vals = []
        for c_idx, (c1, c0) in enumerate(gray):
            m = (r1<<3) | (r0<<2) | (c1<<1) | c0
            val = str(val_dict.get(m, '0'))
            row_vals.append(f'**{val}** (m{m})')
        md += f'| **{gray_labels[r_idx]}** | ' + ' | '.join(row_vals) + ' |\n'
    return md

print("K-map helper ready")
