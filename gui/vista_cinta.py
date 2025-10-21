# ==============================================
# MÓDULO: vista_cinta.py — versión simplificada tipo "Leer Cinta"
# ==============================================

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from backend.cinta import Cinta


class VistaGenerarCinta(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(fill=BOTH, expand=True)
        self.cinta = Cinta()
        self._construir_interfaz()

    # -------------------------------------------
    # Construcción visual
    # -------------------------------------------
    def _construir_interfaz(self):
        # Título principal
        ttk.Label(
            self,
            text="🎲 Generar nueva cinta aleatoria",
            font=("Segoe UI", 18, "bold"),
            bootstyle="dark",
            foreground="#00FFFF"
        ).pack(pady=15)

        # Selector de longitud
        frame_longitud = ttk.Frame(self)
        frame_longitud.pack(pady=10)

        ttk.Label(
            frame_longitud,
            text="Longitud de la cinta:",
            font=("Segoe UI", 12, "bold"),
            foreground="#00FFFF"
        ).pack(side=LEFT, padx=6)

        self.var_longitud = ttk.IntVar(value=50)  # por defecto = 50
        ttk.Spinbox(
            frame_longitud,
            from_=10, to=200,
            textvariable=self.var_longitud,
            width=8,
            bootstyle="secondary"
        ).pack(side=LEFT, padx=6)

        # Botón generar
        ttk.Button(
            self,
            text="Generar Cinta",
            bootstyle="success-outline",
            width=20,
            command=self._generar_cinta
        ).pack(pady=10)

        # Cuadro de texto donde se muestra la cinta generada
        self.text_area = ttk.Text(
            self,
            height=6,
            width=100,
            wrap="word",
            font=("Consolas", 12),
            foreground="#FFFFFF",      # texto blanco
            background="#2B0A4A",      # fondo violeta oscuro
            borderwidth=1,
            relief="solid"
        )
        self.text_area.pack(pady=25)
        self.text_area.configure(state="disabled")

        # Estado inferior
        self.lbl_estado = ttk.Label(
            self,
            text="",
            bootstyle="info",
            foreground="#39FF14"
        )
        self.lbl_estado.pack(pady=5)

    # -------------------------------------------
    # Generar cinta aleatoria
    # -------------------------------------------
    def _generar_cinta(self):
        longitud = self.var_longitud.get()
        self.cinta.generar_aleatoria(longitud)

        # Mostrar cinta en formato texto plano
        texto_cinta = "".join(self.cinta.celdas)
        self.text_area.configure(state="normal")
        self.text_area.delete("1.0", "end")
        self.text_area.insert("1.0", texto_cinta)
        self.text_area.configure(state="disabled")

        # Mostrar mensaje de estado
        self.lbl_estado.config(
            text=f"💾 Cinta generada y guardada ({self.cinta.longitud} símbolos)."
        )
