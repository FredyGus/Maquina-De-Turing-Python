# ==============================================
# vista_guardar.py
# Autor: Fredy Pérez
# Descripción: Permite guardar la cinta modificada
# ==============================================

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox, DISABLED, BOTH


class VistaGuardarCinta(ttk.Frame):
    def __init__(self, parent, cinta_modificada):
        super().__init__(parent)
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
            text="💾 Guardar Cinta Modificada",
            font=("Segoe UI", 18, "bold"),
            foreground="#00FFFF"
        ).pack(pady=(15, 0))

        ttk.Label(
            self,
            text="Visualiza el resultado final y guarda la cinta modificada en un archivo de texto.",
            font=("Segoe UI", 10, "italic"),
            foreground="#AAAAAA"
        ).pack(pady=(0, 15))

        # Frame principal
        frame_main = ttk.Labelframe(self, text="🧠 Cinta Modificada", bootstyle="dark")
        frame_main.pack(fill=X, expand=True, padx=40, pady=10)

        # Cuadro de texto con la cinta modificada
        self.texto_cinta = ttk.Text(
            frame_main,
            height=5,
            wrap="none",
            foreground="#00FFCC",
            background="#230045",
            font=("Consolas", 12, "bold"),
        )
        self.texto_cinta.pack(fill=X, expand=False, padx=10, pady=10)

        if self.cinta_modificada:
            contenido = " ".join(self.cinta_modificada)
        else:
            contenido = "(Sin datos para mostrar)"

        self.texto_cinta.insert("1.0", contenido)
        self.texto_cinta.config(state=DISABLED)

        # Botón Guardar
        ttk.Button(
            self,
            text="💾 Guardar cinta en archivo",
            width=30,
            bootstyle="success-outline",
            command=self._guardar_cinta,
        ).pack(pady=15)

        # Etiqueta de estado
        self.lbl_estado = ttk.Label(
            self,
            text="",
            font=("Segoe UI", 10, "italic"),
            foreground="#39FF14"
        )
        self.lbl_estado.pack(pady=(0, 10))

    # ------------------------------------------
    # Acción: Guardar cinta en archivo
    # ------------------------------------------
    def _guardar_cinta(self):
        if not self.cinta_modificada:
            messagebox.showwarning("Sin datos", "No hay cinta modificada para guardar.")
            return

        ruta = filedialog.asksaveasfilename(
            title="Guardar cinta modificada",
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )

        if not ruta:
            return

        try:
            with open(ruta, "w", encoding="utf-8") as f:
                f.write("".join(self.cinta_modificada))
            self.lbl_estado.config(text=f"✅ Cinta guardada correctamente en:\n{ruta}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar la cinta:\n{e}")
