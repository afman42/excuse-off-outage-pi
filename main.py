import os


text = "I went offline because my container failed its health check. It asked how I was doing, and I forgot to lie."

while len(text) > 120:
    text = text[:120].rstrip()
assert 1 <= len(text) <= 120

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as output_file:
    output_file.write(text)
