# ==============================================
#  MÓDULO: cinta.py
#  Autor: Fredy Pérez
#  Descripción: Generación, lectura y guardado de la cinta
# ==============================================

import random
import os

class Cinta:
    def __init__(self, longitud=50, simbolos=None):
        """Inicializa la cinta con longitud y símbolos permitidos."""
        self.simbolos = simbolos if simbolos else ["0", "1", "^"]
        self.longitud = longitud
        self.celdas = []
        self.ruta_archivo = os.path.join("data", "cinta.txt")
        os.makedirs("data", exist_ok=True)

    # ------------------------------------------------
    # Generar cinta aleatoria
    # ------------------------------------------------
    def generar_aleatoria(self, longitud=50):
        """Genera una cinta aleatoria con símbolos (0,1,^) y la guarda automáticamente."""
        self.longitud = longitud
        self.celdas = [random.choice(self.simbolos) for _ in range(self.longitud)]
        self.guardar()
        print("✅ Cinta generada y guardada automáticamente.\n")

    # ------------------------------------------------
    # Mostrar cinta actual
    # ------------------------------------------------
    def mostrar(self):
        """Imprime la cinta actual en formato legible."""
        if not self.celdas:
            print("⚠️  No hay cinta cargada o generada todavía.\n")
            return
        print("\n📜 CINTA ACTUAL:")
        print("-" * (self.longitud * 2))
        print(" ".join(self.celdas))
        print("-" * (self.longitud * 2))
        print(f"Longitud total: {self.longitud} símbolos\n")

    # ------------------------------------------------
    # Guardar cinta en archivo
    # ------------------------------------------------
    def guardar(self):
        """Guarda la cinta actual en un archivo .txt"""
        with open(self.ruta_archivo, "w", encoding="utf-8") as f:
            f.write("".join(self.celdas))
        print(f"💾 Cinta guardada en {self.ruta_archivo}\n")

    # ------------------------------------------------
    # Leer cinta desde archivo
    # ------------------------------------------------
    def leer_desde_archivo(self):
        """Carga la cinta desde archivo data/cinta.txt"""
        if not os.path.exists(self.ruta_archivo):
            print("❌ No se encontró el archivo cinta.txt\n")
            return
        with open(self.ruta_archivo, "r", encoding="utf-8") as f:
            contenido = f.read().strip()
        # Validación
        if not all(c in self.simbolos for c in contenido):
            print("⚠️  Archivo contiene símbolos no válidos. Se omitió carga.\n")
            return
        self.celdas = list(contenido)
        self.longitud = len(self.celdas)
        print(f"✅ Cinta cargada correctamente ({self.longitud} celdas).\n")
