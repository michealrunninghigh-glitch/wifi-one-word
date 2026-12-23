import os
os.makedirs("/output", exist_ok=True)
line = "Wireless. Emphasis on less."
open("/output/entry.txt", "w", encoding="utf-8").write(line + "\n")
