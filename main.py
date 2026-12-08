import os

LINE = "Three stars: light adequate, water occasional, and my brown tips are a resignation letter, not a personality."

assert 1 <= len(LINE) <= 199, f"LINE must be 1-199 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "LINE must not contain a newline"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
