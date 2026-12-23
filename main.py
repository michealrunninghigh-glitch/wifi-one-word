import os
LINE = "Wireless. Emphasis on less."
for d in ("/output", "output"):
    try:
        os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write(LINE + "\n"); break
    except OSError: pass
