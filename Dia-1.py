from collections import Counter
import math
def resolver(ids: list[int]) -> int:
    conteo = Counter(ids)
    top_3 = [id_num for id_num, _ in conteo.most_common(3)]
    return math.prod(top_3)
if __name__ == "__main__":
    with open("prueba.txt", "r", encoding="utf-8") as f:
        entrada = [int(linea.strip()) for linea in f if linea.strip()]

    resultado = resolver(entrada)
    print("Resultado:", resultado)