import os

LINE = "Inactivity detected mid-apology to your brother after ten silent years. What he got: 'I'm sorry you\u2014'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
