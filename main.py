import os

LINE = "Three stars: light adequate, water occasional, and my brown tips are a resignation letter, not a personality."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
