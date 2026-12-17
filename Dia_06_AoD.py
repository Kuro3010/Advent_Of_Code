from pathlib import Path

base = Path(__file__).resolve().parent


lights_by_id = {}

with open(base / "Dia_06_AoD.txt", "r", encoding="utf-8") as f:
    contenido = f.read().strip()

    for row in contenido.splitlines():
        datos = row.replace("-", ",").split(",")

        id = int(datos[0])

        if id not in lights_by_id:
            lights_by_id[id] = {
                "id": id,
                "connections": set()
            }

        for n in datos[1:]:
            connection = int(n)

            if connection not in lights_by_id:
                lights_by_id[connection] = {
                    "id": connection,
                    "connections": set()
                }

            lights_by_id[id]["connections"].add(connection)
            lights_by_id[connection]["connections"].add(id)

lights = list(lights_by_id.values())

for light in lights:
    if len(light["connections"]) == 2:
        print(f"Light ID: {light['id']}, Light Connections: {light['connections']}")

corner = None

for light in lights:
    if len(light["connections"]) == 2:
        corner = light
for connection in corner["connections"]:
    visited = {corner["id"]}
    previous = corner["id"]
    current = lights_by_id[connection]
    visited.add(connection)

    print(f"\nEmpezamos en: {corner['id']}")
    print(f"Primera conexión: {connection}")

    while len(current["connections"]) != 2:
        print(f"Actual: {current['id']}")
        print(f"Conexiones: {current['connections']}")

        next_light = None

        for n in current["connections"]:
            if n != previous and n not in visited:
                next_light = n
                break

        if next_light is None:
            break

        previous = current["id"]
        visited.add(next_light)
        current = lights_by_id[next_light]

    print(f"Esquina encontrada: {current['id']}")
    print(f"Total visitadas: {len(visited)}")