import os

ENTRY = "I didn't drop your download at 99% — I promoted the last 1% to a cliffhanger so you'd finally look at me."

assert len(ENTRY) <= 180
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
