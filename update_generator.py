with open("generate_lab3_all.py", "r", encoding="utf-8") as f:
    text = f.read()

# Let's inspect where generate_svg_zad3_4 is defined
print("Found zad3_4:", "def generate_svg_zad3_4" in text)
