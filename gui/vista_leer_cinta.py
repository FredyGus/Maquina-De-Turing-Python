# ==============================================
# MÓDULO: vista_leer_cinta.py — versión vapor
# ==============================================

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox
from backend.cinta import Cinta


class VistaLeerCinta(ttk.Frame):
    def __init__(self, parent, cinta_compartida, app):
        super().__init__(parent)
        self.app = app
        self.pack(fill=BOTH, expand=True)
        self.cinta = cinta_compartida  # Instancia compartida del backend
        self._construir_interfaz()

    # -------------------------------------------
    # Construcción visual
    # -------------------------------------------
    def _construir_interfaz(self):
        # Título principal
        ttk.Label(
            self,
            text="📂 Leer cinta desde archivo",
            font=("Segoe UI", 18, "bold"),
            bootstyle="dark",
            foreground="#00FFFF"
        ).pack(pady=15)

        # Botón para abrir archivo
        ttk.Button(
            self,
            text="Seleccionar archivo",
            width=24,
            bootstyle="info-outline", 
            command=self._seleccionar_archivo
        ).pack(pady=10)

        # Cuadro de texto para vista previa
        self.texto_preview = ttk.Text(
            self,
            height=6,
            width=100,
            font=("Consolas", 12),
            wrap="word"
        )
        self.texto_preview.pack(pady=10)

        # Etiqueta de estado inferior
        self.lbl_estado = ttk.Label(
            self,
            text="",
            bootstyle="info",
            foreground="#39FF14"  
        )
        self.lbl_estado.pack(pady=8)

    # -------------------------------------------
    # Acción: seleccionar archivo con diálogo
    # -------------------------------------------
    def _seleccionar_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de cinta",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )

        if not ruta:
            return

        try:
            self._leer_cinta(ruta)
            self.lbl_estado.config(
                text=f"✅ Cinta cargada correctamente desde: {ruta}"
            )
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo leer la cinta:\n{e}")
            
        self.app.cinta_original = self.cinta.celdas.copy()


    # -------------------------------------------
    # Acción: leer cinta del archivo
    # -------------------------------------------
    def _leer_cinta(self, ruta):
        self.cinta.ruta_archivo = ruta
        self.cinta.leer_desde_archivo()

        # Mostrar vista previa en el cuadro de texto
        self.texto_preview.delete("1.0", "end")
        contenido = "".join(self.cinta.celdas)

        # Si es muy larga, mostrar un resumen
        if len(contenido) > 500:
            contenido = contenido[:500] + " ..."

        self.texto_preview.insert("1.0", contenido)

        # Mensaje visual
        self.lbl_estado.config(
            text=f"💾 Cinta cargada ({len(self.cinta.celdas)} símbolos)."
        )
