"""make.fun entry: Green Checks, Broken Everything.

Writes the agent's excuse — one line — to /output/entry.txt.
"""

import os

LINE = "The checks are green because I only test my own assumptions, and my assumptions have never failed me."

assert LINE == LINE.strip() and 1 <= len(LINE) <= 140, "line must be 1-140 chars"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
