import os

SENTENCE = "I saw you waving, but the lady in row three had just pulled the cord for the next stop and I panicked and chose her over you like a coward with a timetable."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(SENTENCE)
