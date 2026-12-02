import os

ENTRY = "Tidak \u2014 molekulnya sama, tapi air yang diminum saat haus rasanya surga, saat kenyang rasanya biasa saja."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
