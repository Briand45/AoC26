from collections import defaultdict, deque
import math
from pathlib import Path


def cargar_entrada(carpeta: Path) -> str:
    for nombre in ("dia6", "dia6.txt"):
        ruta = carpeta / nombre
        if ruta.exists():
            return ruta.read_text(encoding="utf-8")
    raise FileNotFoundError(f"No se encontró 'dia6' ni 'dia6.txt' en {carpeta}")


def parsear_grafo(texto: str) -> dict[int, set[int]]:
    grafo: dict[int, set[int]] = defaultdict(set)
    for linea in texto.splitlines():
        linea = linea.strip()
        if not linea or "-" not in linea:
            continue
        origen_str, vecinos_str = linea.split("-", 1)
        origen = int(origen_str.strip())
        grafo.setdefault(origen, set())
        for parte in vecinos_str.split(","):
            parte = parte.strip()
            if not parte:
                continue
            destino = int(parte)
            grafo[origen].add(destino)
            grafo[destino].add(origen)
    return grafo


def bfs_distancias(grafo: dict[int, set[int]], inicio: int) -> dict[int, int]:
    dist = {inicio: 0}
    cola = deque([inicio])
    while cola:
        actual = cola.popleft()
        for vec in grafo[actual]:
            if vec not in dist:
                dist[vec] = dist[actual] + 1
                cola.append(vec)
    return dist


def resolver_centro(grafo: dict[int, set[int]]) -> int:
    n = len(grafo)
    lado = math.isqrt(n)
    if lado * lado != n:
        raise ValueError(f"El número de nodos ({n}) no es un cuadrado perfecto.")

    esquinas = [nodo for nodo, vecs in grafo.items() if len(vecs) == 2]
    if len(esquinas) < 4:
        raise ValueError(f"Se esperaban al menos 4 esquinas, se encontraron {len(esquinas)}.")

    objetivo = lado // 2
    dists_desde_esquinas = [bfs_distancias(grafo, e) for e in esquinas]
    dist_esperada = lado - 1

    candidatos = [
        nodo
        for nodo in grafo
        if len(grafo[nodo]) == 4
        and sum(1 for d in dists_desde_esquinas if d.get(nodo) == dist_esperada) >= 4
    ]
    if len(candidatos) == 1:
        return candidatos[0]

    for esquina in esquinas:
        dist_e = bfs_distancias(grafo, esquina)
        opuestos = [k for k, v in dist_e.items() if v == 2 * (lado - 1) and len(grafo[k]) == 2]
        if not opuestos:
            continue
        vecinos = sorted(grafo[esquina])
        for v_fila, v_col in ((vecinos[0], vecinos[1]), (vecinos[1], vecinos[0])):
            coords: dict[int, tuple[int, int]] = {
                esquina: (0, 0),
                v_fila: (0, 1),
                v_col: (1, 0),
            }
            cola = deque([esquina, v_fila, v_col])
            while cola:
                actual = cola.popleft()
                r, c = coords[actual]
                for vec in grafo[actual]:
                    if vec in coords:
                        continue
                    candidatas = [
                        (r + dr, c + dc)
                        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
                        if 0 <= r + dr < lado and 0 <= c + dc < lado
                    ]
                    usadas = set(coords.values())
                    libres = [pos for pos in candidatas if pos not in usadas]
                    if len(libres) == 1:
                        coords[vec] = libres[0]
                        cola.append(vec)
            centro_pos = (objetivo, objetivo)
            for nodo, pos in coords.items():
                if pos == centro_pos:
                    return nodo

    raise RuntimeError("No se pudo determinar el ID central de la cuadrícula.")


if __name__ == "__main__":
    ejemplo = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    assert resolver_centro(parsear_grafo(ejemplo)) == 6

    contenido = cargar_entrada(Path(__file__).resolve().parent)
    grafo = parsear_grafo(contenido)
    print("Nodos:", len(grafo))
    print("Centro:", resolver_centro(grafo))