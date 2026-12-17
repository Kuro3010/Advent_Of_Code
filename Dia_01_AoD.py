import csv
from pathlib import Path

base = Path(__file__).resolve().parent

archivo_entrada = base / "Dia_01_AoD.csv"
archivo_final = base / "Dia_01_AoD_ordenado.csv"

counter = {}
with open(archivo_entrada, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader, None)
    for row in reader:
        if row:
            code = row[0].strip()
            counter[code]= counter.get(code, 0) + 1

datos_ordenados = sorted(counter.items(), key=lambda x: x[1], reverse=True)

with open (archivo_final, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["code", "count"])
    writer.writerows(datos_ordenados)

result_1 = 1

for code, count in datos_ordenados[:3]:
    result_1 *= int(code)
print(result_1)

result_2 = 1
for code, count in datos_ordenados[-3:]:
    result_2 *= int(code)
print(result_2)
