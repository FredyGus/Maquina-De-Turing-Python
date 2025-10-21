# ============================================
# mostrar.py — Módulo 4: Mostrar cinta actual
# ============================================

import os

def mostrar_cinta(path_cinta: str, ha: int = None, he: int = None):
    """
    Muestra la cinta actual con el rango [Ha–He] resaltado.
    Si no se especifican Ha y He, muestra la cinta completa sin resalte.
    """

    if not os.path.exists(path_cinta):
        print("❌ No se encontró el archivo de cinta. Genere o cargue una primero.")
        return

    with open(path_cinta, "r") as f:
        cinta = f.read().strip()

    longitud = len(cinta)

    print("\n📜 CINTA ACTUAL:")
    print("-" * 80)

    # Si se definió un rango válido, resaltamos visualmente
    if ha is not None and he is not None and 0 <= ha < he <= longitud:
        cinta_lista = list(cinta)
        rango_mod = cinta_lista[ha:he+1]

        # Resaltamos el rango con corchetes
        print("".join([
            f"[{cinta[i]}]" if ha <= i <= he else cinta[i]
            for i in range(len(cinta))
        ]))

        print("-" * 80)
        print(f"📍 Rango visualizado: posiciones {ha} a {he}")
        print(f"📏 Longitud total: {longitud} símbolos")
        print(f"🔧 Celdas en rango: {len(rango_mod)}")
    else:
        # Si no hay rango definido
        print(cinta)
        print("-" * 80)
        print(f"📏 Longitud total: {longitud} símbolos")

    print()
    