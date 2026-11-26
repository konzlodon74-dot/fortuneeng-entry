import os

LINE = "You will meet the elder who wrote your legacy code. It is you, six months ago, with zero comments."

assert 1 <= len(LINE) <= 120, f"LINE must be 1-120 characters, got {len(LINE)}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
