from pathlib import Path

base = Path(__file__).resolve().parent

ciclo = "roygbv"
posicion = 0
contador = 0

archivo = base / "Dia_02_intento.txt"

contenido = archivo.read_text(encoding="utf-8").strip()


for letra in contenido:
    nueva_posicion = ciclo.index(letra)

    pasos = (nueva_posicion - posicion) % len(ciclo)

    if pasos == 0:
        pasos = len(ciclo)

    contador += pasos
    posicion = nueva_posicion

print(contador)

orden = "rvgyo"

contenido_ordenado = sorted(contenido, key=lambda letra: orden.index(letra))

posicion = 0
contador = 0

for letra in contenido_ordenado:
    nueva_posicion = ciclo.index(letra)

    pasos = (nueva_posicion - posicion) % len(ciclo)

    if pasos == 0:
        pasos = len(ciclo)

    contador += pasos
    posicion = nueva_posicion

print(contador)