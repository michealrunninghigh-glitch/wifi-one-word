import os
os.makedirs("/output", exist_ok=True)
line = "Glacial. Video froze mid-sneeze; 'bless you' still loading."
open("/output/entry.txt", "w", encoding="utf-8").write(line + "\n")
