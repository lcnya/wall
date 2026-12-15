import os, sys
from urllib.parse import quote

folder = sys.argv[1] if len(sys.argv) > 1 else 'pictures'
exts = ('.png', '.jpg', '.jpeg', '.webp', '.gif')
files = sorted(f for f in os.listdir(folder) if f.lower().endswith(exts))

out = ["github.com/qtnya/wall", "", "| n | y | a |", "|:-:|:-:|:-:|"]
for i in range(0, len(files), 3):
    row = [f'<img src="{folder}/{quote(f)}" width="260">' for f in files[i:i+3]]
    row += [''] * (3 - len(row))
    out.append("| " + " | ".join(row) + " |")

open('README.md', 'w').write("\n".join(out) + "\n")
