import re

with open('lab1/Rozwiazania_Zadan_1-8.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

# Load SVGs
svgs = {}
for i in range(1, 9):
    with open(f'lab1/schematy/zad{i}.svg', 'r', encoding='utf-8') as f:
        svgs[i] = f.read()

# Read make_html.py functions
import make_html

# Let's inspect what make_html has
k1 = make_html.kmap_html(make_html.k1_dict)
k2 = make_html.kmap_html(make_html.k2_dict)
k3 = make_html.kmap_html(make_html.k3_dict)
k4 = make_html.kmap_html(make_html.k4_dict)
k5_0 = make_html.kmap_html(make_html.k5_dicts[0], ("G3", "G2"), ("G1", "G0"))
k5_1 = make_html.kmap_html(make_html.k5_dicts[1], ("G3", "G2"), ("G1", "G0"))
k5_2 = make_html.kmap_html(make_html.k5_dicts[2], ("G3", "G2"), ("G1", "G0"))
k5_3 = make_html.kmap_html(make_html.k5_dicts[3], ("G3", "G2"), ("G1", "G0"))

k6_0 = make_html.kmap_html(make_html.k6_dicts[0], ("W3", "W2"), ("W1", "W0"))
k6_1 = make_html.kmap_html(make_html.k6_dicts[1], ("W3", "W2"), ("W1", "W0"))
k6_2 = make_html.kmap_html(make_html.k6_dicts[2], ("W3", "W2"), ("W1", "W0"))
k6_3 = make_html.kmap_html(make_html.k6_dicts[3], ("W3", "W2"), ("W1", "W0"))

k7 = make_html.kmap_html(make_html.k7_dict, ("p", "q"), ("a", "b"))

k8_0 = make_html.kmap_html(make_html.k8_dicts[0], ("A", "B"), ("C", "D"))
k8_1 = make_html.kmap_html(make_html.k8_dicts[1], ("A", "B"), ("C", "D"))
k8_2 = make_html.kmap_html(make_html.k8_dicts[2], ("A", "B"), ("C", "D"))
k8_3 = make_html.kmap_html(make_html.k8_dicts[3], ("A", "B"), ("C", "D"))

with open('make_html.py', 'r', encoding='utf-8') as f:
    orig = f.read()

# Replace the placeholders
replacements = {
    '{kmap_html(k1_dict)}': k1,
    '{svgs[1]}': svgs[1],
    '{kmap_html(k2_dict)}': k2,
    '{svgs[2]}': svgs[2],
    '{kmap_html(k3_dict)}': k3,
    '{svgs[3]}': svgs[3],
    '{kmap_html(k4_dict)}': k4,
    '{svgs[4]}': svgs[4],
    '{kmap_html(k5_dicts[3], ("G3", "G2"), ("G1", "G0"))}': k5_3,
    '{kmap_html(k5_dicts[2], ("G3", "G2"), ("G1", "G0"))}': k5_2,
    '{kmap_html(k5_dicts[1], ("G3", "G2"), ("G1", "G0"))}': k5_1,
    '{kmap_html(k5_dicts[0], ("G3", "G2"), ("G1", "G0"))}': k5_0,
    '{svgs[5]}': svgs[5],
    '{kmap_html(k6_dicts[3], ("W3", "W2"), ("W1", "W0"))}': k6_3,
    '{kmap_html(k6_dicts[2], ("W3", "W2"), ("W1", "W0"))}': k6_2,
    '{kmap_html(k6_dicts[1], ("W3", "W2"), ("W1", "W0"))}': k6_1,
    '{kmap_html(k6_dicts[0], ("W3", "W2"), ("W1", "W0"))}': k6_0,
    '{svgs[6]}': svgs[6],
    '{kmap_html(k7_dict, ("p", "q"), ("a", "b"))}': k7,
    '{svgs[7]}': svgs[7],
    '{kmap_html(k8_dicts[3], ("A", "B"), ("C", "D"))}': k8_3,
    '{kmap_html(k8_dicts[2], ("A", "B"), ("C", "D"))}': k8_2,
    '{kmap_html(k8_dicts[1], ("A", "B"), ("C", "D"))}': k8_1,
    '{kmap_html(k8_dicts[0], ("A", "B"), ("C", "D"))}': k8_0,
    '{svgs[8]}': svgs[8],
}

# Run make_html logic directly to write out html
# Actually we can just run python to write the file!
