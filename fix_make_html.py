with open('make_html.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace all occurrences of f.write(f''' with f.write('''
# and replace the interpolations with separate writes or template strings
import re

# Let's rewrite the write sections cleanly
