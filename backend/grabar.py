# ==============================================
#  MÓDULO: grabar.py
#  Autor: Fredy Pérez
#  Descripción: Guarda la cinta modificada y registra la operación en CSV
# ==============================================

import os
import csv
from datetime import datetime
from cinta import Cinta

def grabar_cinta_modificada(cinta: Cinta, usuario: str = "Anonimo", ha=None, he=None, operaciones=None):
    """Guarda una copia de la cinta actual y registra la acción en CSV."""

    if not cinta.celdas:
        print("⚠️  No hay cinta cargada o generada para guardar.\n")
        return

    os.makedirs("data", exist_ok=True)

    # Crear nombre de archivo con fecha y hora
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nombre_archivo = f"cinta_modificada_{usuario}_{timestamp}.txt"
    ruta = os.path.join("data", nombre_archivo)

    # Escribir contenido de la cinta
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("".join(cinta.celdas))

    print(f"💾 Cinta guardada como: {nombre_archivo}\n")
    print(f"📂 Ubicación: {ruta}\n")

    # Registrar en CSV
    registro_csv = os.path.join("data", "registro_operaciones.csv")
    encabezado = ["Fecha y hora", "Usuario", "Archivo generado", "Longitud cinta", "Ha", "He", "Operaciones realizadas"]

    fila = [
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        usuario,
        nombre_archivo,
        len(cinta.celdas),
        ha if ha is not None else "-",
        he if he is not None else "-",
        len(operaciones) if operaciones else 0
    ]

    nuevo_archivo = not os.path.exists(registro_csv)
    with open(registro_csv, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        if nuevo_archivo:
            writer.writerow(encabezado)
        writer.writerow(fila)

    print("🧾 Registro guardado en registro_operaciones.csv\n")
