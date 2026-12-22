import os

LINE = "At 3%, tell the group chat I read all 312 messages and the 9-minute voice note, and I chose death over replying 'lol'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
