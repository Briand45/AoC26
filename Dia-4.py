from pathlib import Path
def minimo_instrucciones(codigo: str) -> int:
    n = len(codigo)
    for p in range(1, n + 1):
        valido = True
        for r in range(p):
            color = None
            for i in range(r, n, p):
                ch = codigo[i]
                if ch == "?":
                    continue
                if color is None:
                    color = ch
                elif ch != color:
                    valido = False
                    break
            if not valido:
                break
        if valido:
            return p
    return n
def resolver(lineas: list[str]) -> int:
    return sum(
        minimo_instrucciones(linea.strip())
        for linea in lineas
        if linea.strip()
    )
def diagnosticar(lineas: list[str]) -> None:
    limpias = [linea.strip() for linea in lineas if linea.strip()]
    caracteres = sorted({ch for codigo in limpias for ch in codigo})
    print(f"Total códigos: {len(limpias)}")
    print(f"Caracteres encontrados: {caracteres}")
    print("Primeros 3 códigos:", limpias[:3])

    sospechosos = []
    for idx, codigo in enumerate(limpias, start=1):
        minimo = minimo_instrucciones(codigo)
        if minimo == len(codigo) and len(codigo) > 3:
            sospechosos.append((idx, len(codigo), minimo, codigo[:40]))

    if sospechosos:
        print(f"Códigos sin patrón menor (mostrando hasta 5): {sospechosos[:5]}")

if __name__ == "__main__":
    ruta_entrada = Path(__file__).resolve().parent / "dia4.txt"
    with ruta_entrada.open("r", encoding="utf-8") as f:
        lineas = f.readlines()

    ejemplo = [
        "rgbrgbrgbr",
        "?rv",
        "o??v???y",
        "??bg?v??",
        "??b?????",
        "???",
    ]
    assert resolver(ejemplo) == 16
    diagnosticar(lineas)
    print("Resultado:", resolver(lineas))