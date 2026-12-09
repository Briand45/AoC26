from collections import Counter
from pathlib import Path

PATRON = "roygbv"


def pasos_hacia(pos: int, objetivo: int) -> int:
    pasos = (objetivo - pos) % len(PATRON)
    return len(PATRON) if pasos == 0 else pasos


def distancia_total(programa: str, inicio: str = "r") -> int:
    pos = PATRON.index(inicio)
    total = 0

    for color in "".join(programa.split()):
        objetivo = PATRON.index(color)
        total += pasos_hacia(pos, objetivo)
        pos = objetivo

    return total


def reorganizar_y_calcular(programa: str, inicio: str = "r") -> tuple[str, int]:
    letras = "".join(programa.split())
    restantes = Counter(letras)
    pos = PATRON.index(inicio)
    total = 0
    reorganizado = []

    for _ in range(len(letras)):
        mejor_color = None
        mejor_distancia = -1

        for idx, color in enumerate(PATRON):
            if restantes[color] > 0:
                dist = pasos_hacia(pos, idx)
                if dist > mejor_distancia:
                    mejor_distancia = dist
                    mejor_color = color

        reorganizado.append(mejor_color)
        restantes[mejor_color] -= 1
        total += mejor_distancia
        pos = PATRON.index(mejor_color)

    return "".join(reorganizado), total


if __name__ == "__main__":
    assert distancia_total("obbvb") == 16
    assert distancia_total("roygbv") == 11
    assert distancia_total("vbgyor") == 30
    assert distancia_total("vvvvvv") == 35

    assert reorganizar_y_calcular("rybryb")[1] == 32
    assert reorganizar_y_calcular("vrvbvg")[1] == 33

    ruta_archivo = Path(__file__).resolve().parent / "prueba.txt"
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        programa = f.read()

    print("Parte 1 - Distancia total:", distancia_total(programa))
    _, dist_reorganizada = reorganizar_y_calcular(programa)
    print("Parte 2 - Distancia reorganizada:", dist_reorganizada)