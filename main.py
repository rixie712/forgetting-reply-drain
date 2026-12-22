import os

LINE = "My forgotten reply circled the drain for three days, then surfaced apologizing for the apology — with snacks."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
