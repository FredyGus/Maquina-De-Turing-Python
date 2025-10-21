# ==============================================
#  MÓDULO: maquina.py
#  Autor: Fredy Pérez
#  Descripción: Operación manual de la Máquina de Turing
# ==============================================

from backend.cinta import Cinta

class MaquinaTuring:
    def __init__(self, cinta: Cinta):
        self.cinta = cinta
        self.pos_actual = 0
        self.ha = 0
        self.he = 0
        self.historial = []

    # ------------------------------------------------
    def configurar_rango(self):
        """Pide los valores de Ha y He (posiciones válidas en la cinta)."""
        if not self.cinta.celdas:
            print("⚠️  No hay cinta cargada. Genere o cargue una antes.\n")
            return False

        max_index = len(self.cinta.celdas) - 1
        print(f"\nCinta actual: ({len(self.cinta.celdas)} celdas)")
        print(f"Rango permitido: 0 a {max_index}\n")

        try:
            self.ha = int(input("Ingrese posición inicial (Ha): "))
            self.he = int(input("Ingrese posición final (He): "))
        except ValueError:
            print("❌ Entrada no válida. Debe ingresar números enteros.\n")
            return False

        if not (0 <= self.ha <= self.he <= max_index):
            print(f"⚠️  Rango inválido. Debe estar entre 0 y {max_index} (Ha ≤ He)\n")
            return False

        self.pos_actual = self.ha
        print(f"✅ Rango configurado correctamente. Operando de {self.ha} a {self.he}.\n")
        return True

    # ------------------------------------------------
    def operar(self):
        """Ejecuta la simulación manual sobre la cinta dentro del rango definido."""
        if not self.configurar_rango():
            return

        print("⚙️  Iniciando operación manual...")
        print("🧭 Reglas de parada: llegar a He, encontrar ^ o quedarse (N)\n")

        while True:
            simbolo_actual = self.cinta.celdas[self.pos_actual]

            # Si el símbolo actual ya es blanco, detener ejecución
            if simbolo_actual == "^":
                print(f"⚠️  Blanco encontrado en la posición {self.pos_actual}. Ejecución detenida.\n")
                break

            # Mostrar estado
            print(f"\n📍 Posición actual: {self.pos_actual} | Símbolo: {simbolo_actual}")
            print("Símbolos disponibles: 0, 1, ^")

            # Leer nuevo símbolo
            nuevo_simbolo = input(f"Nuevo símbolo (Enter para mantener {simbolo_actual}): ").strip()
            if nuevo_simbolo == "":
                nuevo_simbolo = simbolo_actual
            elif nuevo_simbolo not in ["0", "1", "^"]:
                print("⚠️  Símbolo inválido. Se mantiene el actual.")
                nuevo_simbolo = simbolo_actual

            # Actualizar cinta
            self.cinta.celdas[self.pos_actual] = nuevo_simbolo
            self.historial.append((self.pos_actual, simbolo_actual, nuevo_simbolo))

            # Pedir movimiento y validar límites
            while True:
                movimiento = input("Movimiento (I = izquierda, D = derecha, N = no mover): ").upper().strip()
                if movimiento not in ["I", "D", "N"]:
                    print("⚠️  Opción inválida. Use I, D o N.")
                    continue

                # No mover (N)
                if movimiento == "N":
                    print("🛑 Ejecución detenida por decisión del usuario (N).\n")
                    self.cinta.guardar()
                    self.mostrar_resumen()
                    return

                # Mover a la izquierda
                if movimiento == "I":
                    if self.pos_actual == self.ha:
                        print("🚫 No puede moverse a la izquierda. Límite inferior alcanzado.")
                        # vuelve a preguntar movimiento, no reinicia ciclo
                        continue
                    self.pos_actual -= 1
                    break  # salir del while interno

                # Mover a la derecha
                if movimiento == "D":
                    if self.pos_actual == self.he:
                        print("✅ Se alcanzó la posición final (He). Ejecución terminada.\n")
                        self.cinta.guardar()
                        self.mostrar_resumen()
                        return
                    self.pos_actual += 1
                    break  # salir del while interno
                
            # Si nos movimos a una celda con blanco, mostrar posicion y detener
            if self.cinta.celdas[self.pos_actual] == "^":
                print(f"\n📍 Posición actual: {self.pos_actual} | Símbolo: ^")
                print("⚠️  Blanco encontrado al llegar a esta posición. Ejecución detenida.\n")
                break
            
        # Guardar resultados
        self.cinta.guardar()
        self.mostrar_resumen()

    # ------------------------------------------------
    def mostrar_resumen(self):
        """Muestra la cinta modificada y el historial de operaciones."""
        print("\n📜 CINTA FINAL:")
        print("-" * (len(self.cinta.celdas) * 2))
        print(" ".join(self.cinta.celdas))
        print("-" * (len(self.cinta.celdas) * 2))

        print("\n🧾 HISTORIAL DE OPERACIONES:")
        for paso, (pos, leido, nuevo) in enumerate(self.historial, start=1):
            print(f"{paso:02d}. Pos {pos}: {leido} → {nuevo}")

        print(f"\n✅ Ejecución finalizada. {len(self.historial)} operaciones registradas.\n")
