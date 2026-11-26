"""One-line entry for make.fun: Ship It Friday."""

import os

# A git commit message written seconds before breaking prod on Friday.

LINE = "feat: deploy to prod on Friday at 4:59pm because the tests were green and my judgment was not"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
