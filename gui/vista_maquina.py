# ==============================================
# MÓDULO: vista_maquina.py
# Autor: Fredy Pérez
# Descripción: Interfaz gráfica para operar manualmente
#              la Máquina de Turing con rangos (Ha–He).
# ==============================================

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import filedialog, messagebox, END
import tkinter.font as tkFont
from backend.maquina_def import MaquinaDefinicion
from backend.cinta import Cinta
from backend.maquina import MaquinaTuring


class VistaOperarMaquina(ttk.Frame):
    def __init__(self, parent, cinta_compartida, app):
        super().__init__(parent)
        self.app = app
        self.pack(fill=BOTH, expand=True)

        # ---- Estado interno ----
        self.mtdef = None
        self.cinta = cinta_compartida
        self.maquina = None
        self.pos_actual = 0
        self.ha = 0
        self.he = 0
        self.historial = []
        self.rango_configurado = False
        self.estado_operacion = "esperando_simbolo"

        # Construir interfaz
        self._construir_interfaz()

    # =====================================================
    # CONSTRUCCIÓN VISUAL
    # =====================================================
    def _construir_interfaz(self):
        ttk.Label(
            self,
            text="⚙️ Operar Máquina de Turing",
            font=("Segoe UI", 18, "bold"),
            foreground="#00FFFF",
        ).pack(pady=15)

        ttk.Button(
            self,
            text="Seleccionar archivo .mtdef",
            bootstyle="info-outline",
            width=25,
            command=self._seleccionar_mtdef,
        ).pack(pady=8)

        contenedor = ttk.Frame(self)
        contenedor.pack(fill=BOTH, expand=True, padx=40, pady=10)
        contenedor.rowconfigure((0, 1, 2, 3), weight=1)
        contenedor.columnconfigure(0, weight=1)

        # ===============================
        # SECCIÓN 1: Resumen + Tabla
        # ===============================
        frame_superior = ttk.Frame(contenedor)
        frame_superior.grid(row=0, column=0, sticky="nsew", pady=5)
        frame_superior.columnconfigure((0, 1), weight=1, uniform="cols")

        # --- RESUMEN DE LA MÁQUINA ---
        frame_resumen = ttk.Labelframe(frame_superior, text="Resumen de la Máquina", bootstyle="dark")
        frame_resumen.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        ttk.Label(
            frame_resumen,
            text="📘 Información general:",
            font=("Segoe UI", 12, "bold"),
            foreground="#00FFFF",
        ).pack(pady=(5, 0))

        self.texto_resumen = ttk.Text(
            frame_resumen,
            wrap="word",
            foreground="#00FFCC",
            background="#230045",
            font=("Consolas", 11, "bold"),
            height=4,
        )
        self.texto_resumen.pack(fill=BOTH, expand=True, padx=8, pady=8)

        # --- TABLA DE TRANSICIONES ---
        frame_tabla = ttk.Labelframe(frame_superior, text="Tabla de transiciones", bootstyle="dark")
        frame_tabla.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

        ttk.Label(
            frame_tabla,
            text="📋 Transiciones definidas:",
            font=("Segoe UI", 12, "bold"),
            foreground="#00FFFF",
        ).pack(pady=(5, 0))

        style = ttk.Style()
        style.configure("Custom.Treeview", font=("Consolas", 11, "bold"), rowheight=26)
        style.configure("Custom.Treeview.Heading", font=("Segoe UI", 10, "bold"))

        columnas = ("Estado", "Símbolo leído", "Nuevo estado", "Símbolo escrito", "Movimiento")
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=columnas,
            show="headings",
            style="Custom.Treeview",
            height=4_,
        )

        font_heading = tkFont.Font(font=("Segoe UI", 11, "bold"))
        for col in columnas:
            self.tabla.heading(col, text=col)
            ancho_texto = font_heading.measure(col)
            self.tabla.column(
                col,
                anchor="center",
                stretch=True,
                width=min(ancho_texto, 180),
                minwidth=ancho_texto,
            )
        self.tabla.pack(fill=BOTH, expand=True, padx=1, pady=8)

        # ===============================
        # SECCIÓN 2: Configurar rango
        # ===============================
        frame_rango = ttk.Frame(contenedor)
        frame_rango.grid(row=1, column=0, sticky="ew", pady=(8, 5))

        ttk.Label(frame_rango, text="Posición inicial (Ha):", foreground="white").pack(side=LEFT, padx=5)
        self.entry_ha = ttk.Entry(frame_rango, width=6)
        self.entry_ha.pack(side=LEFT, padx=5)

        ttk.Label(frame_rango, text="Posición final (He):", foreground="white").pack(side=LEFT, padx=5)
        self.entry_he = ttk.Entry(frame_rango, width=6)
        self.entry_he.pack(side=LEFT, padx=5)

        ttk.Button(
            frame_rango,
            text="Configurar rango",
            bootstyle="secondary-outline",
            command=self._configurar_rango,
        ).pack(side=LEFT, padx=10)

        # ===============================
        # SECCIÓN 3: Cinta
        # ===============================
        self.frame_cinta = ttk.Labelframe(contenedor, text="Cinta actual", bootstyle="dark")
        self.frame_cinta.grid(row=2, column=0, sticky="nsew", pady=(5, 5))
        self.frame_cinta.grid_remove()  # oculta al inicio

        # === CONTENEDOR PARA CENTRAR VERTICALMENTE ===
        frame_texto = ttk.Frame(self.frame_cinta)
        frame_texto.pack(fill=BOTH, expand=True)
        
        self.texto_cinta = ttk.Text(
            frame_texto,
            height=4,
            wrap="none",
            foreground="#00FFCC",
            background="#230045",
            font=("Consolas", 11, "bold"),
        )
        # self.texto_cinta.tag_configure("centrado", justify="center")
        
        self.texto_cinta.pack(pady="20", padx="10", fill=BOTH, expand=True)


        # ===============================
        # SECCIÓN 4: Operación manual
        # ===============================
        frame_op = ttk.Labelframe(contenedor, text="Operar cabezal", bootstyle="dark")
        frame_op.grid(row=3, column=0, sticky="ew", pady=(5, 10))

        ttk.Label(frame_op, text="Escribir símbolo:", foreground="white").pack(side=LEFT, padx=8)
        self.botones_simbolo = []
        for simbolo in ["0", "1", "^"]:
            b = ttk.Button(
                frame_op,
                text=simbolo,
                width=3,
                bootstyle="info-outline",
                command=lambda s=simbolo: self._escribir_simbolo_directo(s),
            )
            b.pack(side=LEFT, padx=3)
            self.botones_simbolo.append(b)

        ttk.Label(frame_op, text="Movimiento:", foreground="white").pack(side=LEFT, padx=(15, 5))
        self.btn_izq = ttk.Button(frame_op, text="← Izquierda", bootstyle="secondary-outline",
                                  command=lambda: self._mover("I"))
        self.btn_izq.pack(side=LEFT, padx=5)
        self.btn_mant = ttk.Button(frame_op, text="⟳ Mantener", bootstyle="warning-outline",
                                   command=lambda: self._mover("N"))
        self.btn_mant.pack(side=LEFT, padx=5)
        self.btn_der = ttk.Button(frame_op, text="Derecha →", bootstyle="secondary-outline",
                                  command=lambda: self._mover("D"))
        self.btn_der.pack(side=LEFT, padx=5)

        self._bloquear_controles(True)  # todos los botones desactivados inicialmente

        self.lbl_estado = ttk.Label(self, text="", foreground="#39FF14", font=("Segoe UI", 10, "bold"))
        self.lbl_estado.pack(pady=8)

    # =====================================================
    # FUNCIONALIDAD
    # =====================================================
    def _seleccionar_mtdef(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivo MTDEF", "*.mtdef")])
        if not ruta:
            return

        self.mtdef = MaquinaDefinicion()
        self.mtdef.cargar_desde_archivo(ruta)

        self.texto_resumen.delete("1.0", END)
        self.texto_resumen.insert("1.0", self.mtdef.obtener_resumen())

        for i in self.tabla.get_children():
            self.tabla.delete(i)
        for fila in self.mtdef.obtener_tabla():
            self.tabla.insert("", END, values=fila)

        self.lbl_estado.config(text=f"✅ Máquina cargada correctamente desde: {ruta}")

        # No carga cinta automáticamente
        if not self.cinta.celdas:
            messagebox.showwarning("Cinta no cargada", "⚠️ Debes leer primero una cinta desde la sección 'Leer Cinta'.")
            return

        self.maquina = MaquinaTuring(self.cinta)
        self._bloquear_controles(True)
        self.rango_configurado = False
        self.frame_cinta.grid_remove()

    def _configurar_rango(self):
        if not self.maquina:
            messagebox.showwarning("Máquina no cargada", "⚠️ Carga un archivo .mtdef antes de configurar el rango.")
            return
        try:
            ha = int(self.entry_ha.get())
            he = int(self.entry_he.get())
            max_index = len(self.cinta.celdas) - 1

            if ha < 0 or he < 0 or ha > he or he > max_index:
                messagebox.showerror("Rango inválido", "Ha y He deben ser enteros positivos y cumplir Ha ≤ He dentro del tamaño de la cinta.")
                return

            self.maquina.ha, self.maquina.he = ha, he
            self.pos_actual = ha
            self.rango_configurado = True
            self.lbl_estado.config(text=f"✅ Rango configurado: Ha={ha}, He={he}")
            self.frame_cinta.grid()  # mostrar cinta
            self._actualizar_cinta()
            self._bloquear_controles(False, "simbolo")
            self.estado_operacion = "esperando_simbolo"
        except ValueError:
            messagebox.showerror("Error", "Debe ingresar números enteros válidos.")

    def _actualizar_cinta(self):
        if not self.rango_configurado:
            return
        self.texto_cinta.delete("1.0", END)
        cinta_visual = "".join(
            f"[{s}]" if i == self.pos_actual else f" {s} "
            for i, s in enumerate(self.cinta.celdas)
        )
        self.texto_cinta.insert("1.0", cinta_visual, "centrado")

    def _escribir_simbolo_directo(self, simbolo):
        if not self.rango_configurado:
            messagebox.showwarning("Rango no configurado", "⚠️ Debes configurar primero el rango antes de operar.")
            return
    
        if self.estado_operacion != "esperando_simbolo":
            messagebox.showinfo("Aviso", "💡 Primero debes mover el cabezal antes de escribir otro símbolo.")
            return
    
        simbolo_actual = self.cinta.celdas[self.pos_actual]
        self.cinta.celdas[self.pos_actual] = simbolo
        self.maquina.historial.append((self.pos_actual, simbolo_actual, simbolo))
        self._actualizar_cinta()
        self.lbl_estado.config(text=f"✏️ Pos {self.pos_actual}: {simbolo_actual} → {simbolo}")
    
        # Cambiar modo: ahora se permite mover
        self._bloquear_controles(False, "movimiento")
        self.estado_operacion = "esperando_movimiento"
        
    def _mover(self, direccion):
        if not self.rango_configurado:
            messagebox.showwarning("Rango no configurado", "⚠️ Debes configurar el rango antes de mover el cabezal.")
            return

        if self.estado_operacion != "esperando_movimiento":
            messagebox.showinfo("Aviso", "💡 Debes escribir un símbolo antes de mover el cabezal.")
            return

        # No verificar blanco actual (puede ser recién escrito)
        nueva_pos = self.pos_actual

        if direccion == "I":
            if self.pos_actual <= self.maquina.ha:
                messagebox.showwarning("Límite alcanzado", "🚫 No puede moverse más a la izquierda.")
                return
            nueva_pos -= 1
        elif direccion == "D":
            if self.pos_actual >= self.maquina.he:
                messagebox.showinfo("Fin del rango", "✅ Se alcanzó la posición final (He).")
                self._finalizar_ejecucion()
                return
            nueva_pos += 1
        else:
            messagebox.showinfo("Ejecución detenida", "🛑 Se decidió no mover el cabezal.")
            self._finalizar_ejecucion()
            return

        # Ahora mover el cabezal
        self.pos_actual = nueva_pos
        self._actualizar_cinta()

        # Verificar blanco SOLO en la nueva posición
        if self.cinta.celdas[self.pos_actual] == "^":
            messagebox.showinfo("Ejecución detenida", "⚠️ Se encontró un símbolo blanco (^).")
            self._finalizar_ejecucion()
            return
        
        # Verificar blanco o posición final después de moverse
        if self.cinta.celdas[self.pos_actual] == "^":
            messagebox.showinfo("Ejecución detenida", "⚠️ Se encontró un símbolo blanco (^).")
            self._finalizar_ejecucion()
            return

        if self.pos_actual == self.maquina.he:
            messagebox.showinfo("Fin del rango", "✅ Se alcanzó la posición final (He).")
            self._finalizar_ejecucion()
            return

        # ✅ Si todo sigue bien, permitir escribir
        self.lbl_estado.config(text=f"➡ Posición actual: {self.pos_actual}")
        self._bloquear_controles(False, "simbolo")
        self.estado_operacion = "esperando_simbolo"
        
        
    def _finalizar_ejecucion(self):
        """Finaliza la ejecución manual de la máquina."""
        self._bloquear_controles(True)
        self._mostrar_resumen()

        # ✅ Guardar en memoria sin sobrescribir archivo
        self.app.cinta_modificada = self.cinta.celdas.copy()
        self.lbl_estado.config(
            text="✅ Ejecución finalizada. Puedes ver la cinta modificada en 'Mostrar Cinta'."
        )

    def _mostrar_resumen(self):
        """Muestra un resumen de los cambios realizados."""
        resumen = "\n".join(
            [f"{i+1:02d}. Pos {p}: {l} → {n}" for i, (p, l, n) in enumerate(self.maquina.historial)]
        )

        messagebox.showinfo(
            "Resumen de ejecución",
            f"Cinta final:\n{''.join(self.cinta.celdas)}\n\nHistorial:\n{resumen}",
        )


    def _bloquear_controles(self, estado=True, modo=None):
        """
        Controla la activación de los botones según el estado de la operación.
        estado=True -> todo desactivado
        modo='simbolo' -> solo botones de símbolo activos
        modo='movimiento' -> solo botones de movimiento activos
        """
        for b in self.botones_simbolo + [self.btn_izq, self.btn_mant, self.btn_der]:
            b.config(state=DISABLED)

        if estado:
            return

        if modo == "simbolo":
            for b in self.botones_simbolo:
                b.config(state=NORMAL)
        elif modo == "movimiento":
            for b in [self.btn_izq, self.btn_mant, self.btn_der]:
                b.config(state=NORMAL)
