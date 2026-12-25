import os
LINE = "In 2030, my fridge will order the groceries, my watch will scold me for eating them, and both will send my mother a weekly report titled 'He is Trying.'"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert 1 <= len(LINE) <= 180 and LINE.strip() == LINE and chr(10) not in LINE
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
