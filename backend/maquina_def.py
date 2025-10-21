# ==============================================
# MÓDULO: maquina_def.py
# Autor: Fredy Pérez
# Descripción: Carga y representación de la
#              definición formal (.mtdef) de una
#              Máquina de Turing.
# ==============================================

import re
from pathlib import Path


class MaquinaDefinicion:
    def __init__(self):
        self.estados = []
        self.estado_inicial = None
        self.estado_aceptacion = None
        self.estado_error = None
        self.alfabeto = []
        self.transiciones = {}  # {(estado, simbolo_leido): (nuevo_estado, simbolo_escrito, movimiento)}

    # ---------------------------------------------------------
    # Cargar la definición desde un archivo .mtdef
    # ---------------------------------------------------------
    def cargar_desde_archivo(self, ruta_archivo: str):
        ruta = Path(ruta_archivo)
        if not ruta.exists():
            raise FileNotFoundError(f"No se encontró el archivo: {ruta}")

        with open(ruta, "r", encoding="utf-8") as f:
            lineas = [line.strip() for line in f.readlines() if line.strip()]

        # Expresiones regulares
        patron_lista = re.compile(r"\((.*?)\)")
        patron_transicion = re.compile(
            r"MT\s*\((.*?)\s*,\s*(.*?)\)\s*=\s*\((.*?)\s*,\s*(.*?)\s*,\s*(.*?)\)"
        )

        for linea in lineas:
            if linea.startswith("Estados"):
                self.estados = self._extraer_lista(linea, patron_lista)
            elif linea.startswith("Inicial"):
                self.estado_inicial = self._extraer_unico(linea, patron_lista)
            elif linea.startswith("Ha"):
                self.estado_aceptacion = self._extraer_unico(linea, patron_lista)
            elif linea.startswith("He"):
                self.estado_error = self._extraer_unico(linea, patron_lista)
            elif linea.startswith("Alfabeto"):
                self.alfabeto = self._extraer_lista(linea, patron_lista)
            elif linea.startswith("MT"):
                match = patron_transicion.search(linea)
                if match:
                    estado, simbolo, nuevo_estado, nuevo_simbolo, mov = match.groups()
                    self.transiciones[(estado.strip(), simbolo.strip())] = (
                        nuevo_estado.strip(),
                        nuevo_simbolo.strip(),
                        mov.strip().upper(),
                    )

    # ---------------------------------------------------------
    # Métodos auxiliares de extracción
    # ---------------------------------------------------------
    def _extraer_lista(self, linea, patron):
        match = patron.search(linea)
        if match:
            return [x.strip() for x in match.group(1).split(",")]
        return []

    def _extraer_unico(self, linea, patron):
        match = patron.search(linea)
        return match.group(1).strip() if match else None

    # ---------------------------------------------------------
    # Generar resumen textual
    # ---------------------------------------------------------
    def obtener_resumen(self) -> str:
        return (
            f"Estados: {', '.join(self.estados)}\n"
            f"Estado inicial: {self.estado_inicial}\n"
            f"Estado de aceptación (Ha): {self.estado_aceptacion}\n"
            f"Estado de error (He): {self.estado_error}\n"
            f"Alfabeto: {', '.join(self.alfabeto)}\n"
            f"Transiciones definidas: {len(self.transiciones)}"
        )

    # ---------------------------------------------------------
    # Retornar tabla estructurada de transiciones
    # ---------------------------------------------------------
    def obtener_tabla(self):
        tabla = []
        for (estado, simbolo), (nuevo, escrito, mov) in self.transiciones.items():
            tabla.append((estado, simbolo, nuevo, escrito, mov))
        return tabla
