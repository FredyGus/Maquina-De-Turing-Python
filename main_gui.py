# ==============================================
#  main_gui.py
#  Autor: Fredy Pérez
#  Descripción: Interfaz principal (GUI) para la Máquina de Turing
# ==============================================

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import tkinter as tk
from tkinter import messagebox
from gui.vista_cinta import VistaGenerarCinta
from gui.vista_leer_cinta import VistaLeerCinta
from gui.vista_maquina import VistaOperarMaquina
from gui.vista_mostrar import VistaMostrarCinta
from gui.vista_guardar import VistaGuardarCinta
from backend.cinta import Cinta




# -----------------------------------------------
#  Clase principal de la aplicación
# -----------------------------------------------
class MTApp(ttk.Window):
    def __init__(self):
        super().__init__(
            title="Emulador MT - Interfaz Grafica",
            themename="vapor",
            resizable=(True, True)
            )

        self.title("Emulador MT — Interfaz Gráfica")
        self.geometry("1280x650")

        self.update_idletasks()
        ancho = 1280
        alto = 650
        x = (self.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self.winfo_screenheight() // 2) - (alto // 2)
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        self.resizable(False, False)        

        # self.title("Emulador MT — Interfaz Gráfica")
        # self.geometry("1280x650")
        # self.resizable(False, False)

        # Estado
        self.usuario = None
        self.frame_actual = None
        
        # Instancia compartida de la cinta
        self.cinta_compartida = Cinta()
        
        # Estados de cinta (original y modificada)
        self.cinta_original = []
        self.cinta_modificada = []


        # Inicializar interfaz
        self._crear_sidebar()
        self._crear_contenedor()
        self._mostrar_inicio()

    # -------------------------------------------------
    # Sidebar lateral
    # -------------------------------------------------
    def _crear_sidebar(self):
        sidebar = ttk.Frame(self, bootstyle="dark", width=200)
        sidebar.pack(side=LEFT, fill=Y)

        # Título
        ttk.Label(sidebar, text="🧠 Emulador MT", font=("Segoe UI", 13, "bold")).pack(pady=15)

        botones = [
            ("🏠  Inicio", self._mostrar_inicio),
            ("🎲  Generar Cinta", self._mostrar_generar_cinta),
            ("📂  Leer Cinta", self._mostrar_leer_cinta),
            ("⚙️  Operar Máquina", self._mostrar_operar_maquina),
            ("👁️  Mostrar Cinta", self._mostrar_mostrar_cinta),
            ("💾  Grabar", self._mostrar_grabar),
            ("🚪  Salir", self._salir_app)
        ]

        for texto, comando in botones:
            ttk.Button(sidebar, text=texto, command=comando, width=20, bootstyle="secondary-outline").pack(pady=5, padx=5)

    # -------------------------------------------------
    # Contenedor central dinámico
    # -------------------------------------------------
    def _crear_contenedor(self):
        self.frame_contenido = ttk.Frame(self, bootstyle="dark")
        self.frame_contenido.pack(side=LEFT, fill=BOTH, expand=True, padx=10, pady=10)

    def _limpiar_contenido(self):
        if self.frame_actual:
            self.frame_actual.destroy()

    # -------------------------------------------------
    # Distintas vistas
    # -------------------------------------------------
    def _mostrar_inicio(self):
        self._limpiar_contenido()
        frame = ttk.Frame(self.frame_contenido)
        frame.pack(expand=True, fill=BOTH)

        ttk.Label(frame, text="💡 Bienvenido al Emulador de Máquina de Turing", font=("Segoe UI", 16, "bold")).pack(pady=30)
        ttk.Label(frame, text="Utiliza el panel lateral para navegar entre los módulos.", font=("Segoe UI", 11)).pack(pady=10)
        ttk.Label(frame, text="Versión gráfica desarrollada con Python + ttkbootstrap", font=("Segoe UI", 9, "italic")).pack(pady=10)

        self.frame_actual = frame

    def _mostrar_generar_cinta(self):
        self._limpiar_contenido()
        frame = VistaGenerarCinta(self.frame_contenido)
        self.frame_actual = frame
        
    def _mostrar_leer_cinta(self):
        self._limpiar_contenido()
        frame = VistaLeerCinta(self.frame_contenido, self.cinta_compartida, app=self)
        self.frame_actual = frame


    def _mostrar_operar_maquina(self):
        self._limpiar_contenido()
        frame = VistaOperarMaquina(self.frame_contenido, self.cinta_compartida, app=self)
        self.frame_actual = frame



    def _mostrar_mostrar_cinta(self):
        self._limpiar_contenido()
        frame = VistaMostrarCinta(
            self.frame_contenido,
            self.cinta_original,
            self.cinta_modificada
        )
        self.frame_actual = frame
        
        
    def _mostrar_grabar(self):
        self._limpiar_contenido()
        frame = VistaGuardarCinta(self.frame_contenido, self.cinta_modificada)
        self.frame_actual = frame


    # -------------------------------------------------
    # Placeholder temporal (para las siguientes vistas)
    # -------------------------------------------------
    def _mostrar_placeholder(self, titulo):
        self._limpiar_contenido()
        frame = ttk.Frame(self.frame_contenido)
        frame.pack(expand=True, fill=BOTH)

        ttk.Label(frame, text=titulo, font=("Segoe UI", 15, "bold")).pack(pady=20)
        ttk.Label(frame, text="Esta sección está en desarrollo...", font=("Segoe UI", 10, "italic")).pack(pady=10)

        self.frame_actual = frame

    # -------------------------------------------------
    # Cerrar aplicación
    # -------------------------------------------------
    def _salir_app(self):
        if messagebox.askyesno("Salir", "¿Deseas salir del Emulador?"):
            self.destroy()

# -------------------------------------------------
# Punto de entrada
# -------------------------------------------------
if __name__ == "__main__":
    app = MTApp()
    app.mainloop()
