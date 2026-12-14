import os

ENTRY = "Sorry I'm late — I put my shoes on the wrong feet, walked in circles, and had to wait for myself to catch up."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
