# ==============================================
# main.py — Programa principal (menú)
# ==============================================

import os
from cinta import Cinta
from backend.maquina import MaquinaTuring
from mostrar import mostrar_cinta
from grabar import grabar_cinta_modificada

PATH_CINTA = "data/cinta.txt"

def main():
    cinta = Cinta()
    maquina = MaquinaTuring(cinta)
    ultimo_ha = None
    ultimo_he = None

    while True:
        print("======== MÁQUINA DE TURING ========")
        print("1. Generar nueva cinta aleatoria")
        print("2. Leer cinta desde archivo")
        print("3. Operar máquina manualmente")
        print("4. Mostrar cinta actual")
        print("5. Grabar cinta modificada")
        print("6. Salir")
        print("===================================")


        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            cinta.generar_aleatoria()

        elif opcion == "2":
            cinta.leer_desde_archivo()

        elif opcion == "3":
            # Ejecutar operación manual
            maquina.operar()
            # Guardamos los rangos usados para luego mostrar el rango trabajado
            ultimo_ha = maquina.ha
            ultimo_he = maquina.he

        elif opcion == "4":
            if ultimo_ha is not None and ultimo_he is not None:
                mostrar_cinta(PATH_CINTA, ultimo_ha, ultimo_he)
            else:
                print("⚠️  No se ha operado ninguna cinta todavía. Mostrando cinta completa.")
                mostrar_cinta(PATH_CINTA)
               
        elif opcion == "5":
            usuario = input("👤 Ingrese su nombre para registrar la grabación: ").strip()
            if not usuario:
                usuario = "Anonimo"
            grabar_cinta_modificada(cinta, usuario, ultimo_ha, ultimo_he, getattr(maquina, "historial", []))
       
        elif opcion == "6":
            print("👋 Saliendo del programa...")
            break

        else:
            print("❌ Opción inválida. Intente de nuevo.")

        input("\nPresione Enter para continuar...")
        os.system('cls' if os.name == 'nt' else 'clear')


if __name__ == "__main__":
    main()
