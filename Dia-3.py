from pathlib import Path


def contar_cuadrados(lineas: list[str]) -> int:
    filas = [fila.strip() for fila in lineas if fila.strip()]
    if not filas:
        return 0

    alto = len(filas)
    ancho = len(filas[0])

    # Guardamos los árboles agrupados por fila para acelerar la búsqueda
    arboles_por_fila: list[set[int]] = [set() for _ in range(alto)]
    for r, fila in enumerate(filas):
        for c, ch in enumerate(fila):
            if ch == "#":
                arboles_por_fila[r].add(c)

    total = 0
    for r in range(alto):
        cols_r = arboles_por_fila[r]
        if not cols_r:
            continue

        max_d = min(alto - 1 - r, ancho - 1)
        for d in range(1, max_d + 1):
            cols_abajo = arboles_por_fila[r + d]
            if not cols_abajo:
                continue

            # Columnas que tienen árbol en ambas filas (arriba y abajo)
            cols_comunes = cols_r & cols_abajo
            if len(cols_comunes) < 2:
                continue

            for c in cols_comunes:
                if (c + d) in cols_comunes:
                    total += 1

    return total
if __name__ == "__main__":
    ruta_entrada = Path(__file__).resolve().parent / "entrada.txt"
    with ruta_entrada.open("r", encoding="utf-8") as f:
        lineas = f.readlines()

    print("Resultado:", contar_cuadrados(lineas))