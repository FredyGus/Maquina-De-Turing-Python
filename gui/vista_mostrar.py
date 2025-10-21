# ==============================================
# vista_mostrar.py
# Autor: Fredy Pérez
# Descripción: Comparación visual entre cinta original y modificada (altura uniforme)
# ==============================================

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import DISABLED, BOTH


class VistaMostrarCinta(ttk.Frame):
    def __init__(self, parent, cinta_original, cinta_modificada):
        super().__init__(parent)
        self.cinta_original = cinta_original
        self.cinta_modificada = cinta_modificada
        self.pack(fill=BOTH, expand=True)
        self._construir_interfaz()

    # ------------------------------------------
    # Construcción visual
    # ------------------------------------------
    def _construir_interfaz(self):
        # Título principal
        ttk.Label(
            self,
            text="👁️ Comparación de Cintas",
            font=("Segoe UI", 18, "bold"),
            foreground="#00FFFF"
        ).pack(pady=(10, 0))

        ttk.Label(
            self,
            text="Comparación visual entre la cinta original y la cinta resultante tras operar la máquina.",
            font=("Segoe UI", 10, "italic"),
            foreground="#AAAAAA"
        ).pack(pady=(0, 15))

        # Contenedor principal usando GRID
        contenedor = ttk.Frame(self)
        contenedor.pack(fill=BOTH, expand=True, padx=40, pady=10)
        contenedor.columnconfigure(0, weight=1)
        contenedor.rowconfigure(0, weight=1)
        contenedor.rowconfigure(2, weight=1)

        # =====================================================
        # 🟣 CINTA ORIGINAL
        # =====================================================
        frame_original = ttk.Labelframe(contenedor, bootstyle="dark")
        frame_original.grid(row=0, column=0, sticky="nsew", pady=(0, 8))

        ttk.Label(
            frame_original,
            text="🧾 Cinta Original",
            font=("Segoe UI", 12, "bold"),
            foreground="#FF66CC"
        ).pack(anchor="w", padx=15, pady=(5, 0))

        texto_original = ttk.Text(
            frame_original,
            height=5,  # Altura equilibrada
            wrap="none",
            foreground="#FF99DD",
            background="#230045",
            font=("Consolas", 11, "bold"),
        )
        texto_original.pack(fill=BOTH, expand=False, padx=10, pady=8)
        texto_original.insert("1.0", " ".join(self.cinta_original) if self.cinta_original else "(Sin datos)")
        texto_original.config(state=DISABLED)

        # =====================================================
        # SEPARADOR VISUAL
        # =====================================================
        ttk.Separator(contenedor, orient="horizontal").grid(row=1, column=0, sticky="ew", pady=5)

        # =====================================================
        # CINTA MODIFICADA
        # =====================================================
        frame_modificada = ttk.Labelframe(contenedor, bootstyle="dark")
        frame_modificada.grid(row=2, column=0, sticky="nsew", pady=(5, 0))

        ttk.Label(
            frame_modificada,
            text="🧠 Cinta Modificada",
            font=("Segoe UI", 12, "bold"),
            foreground="#00FFCC"
        ).pack(anchor="w", padx=15, pady=(5, 0))

        texto_modificada = ttk.Text(
            frame_modificada,
            height=5,  # Misma altura exacta que el superior
            wrap="none",
            foreground="#00FFCC",
            background="#230045",
            font=("Consolas", 11, "bold"),
        )
        texto_modificada.pack(fill=BOTH, expand=False, padx=10, pady=8)
        texto_modificada.insert("1.0", " ".join(self.cinta_modificada) if self.cinta_modificada else "(Sin datos)")
        texto_modificada.config(state=DISABLED)
