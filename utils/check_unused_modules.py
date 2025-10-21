import os
import re
from pathlib import Path

# === CONFIGURACIÓN ===
PROJECT_ROOT = Path(__file__).resolve().parent.parent  # Ajusta según tu ubicación
EXCLUDED_DIRS = {"__pycache__", "venv", ".git"}
EXCLUDED_FILES = {"__init__.py", "check_unused_modules.py"}

# === FUNCIONES ===
def listar_archivos_py(root: Path):
    """Devuelve todos los archivos .py del proyecto"""
    archivos = []
    for dirpath, dirnames, filenames in os.walk(root):
        # Ignorar carpetas innecesarias
        dirnames[:] = [d for d in dirnames if d not in EXCLUDED_DIRS]
        for f in filenames:
            if f.endswith(".py") and f not in EXCLUDED_FILES:
                archivos.append(Path(dirpath) / f)
    return archivos


def extraer_imports(ruta: Path):
    """Extrae módulos importados dentro de un archivo Python (soporta submódulos)"""
    contenido = ruta.read_text(encoding="utf-8", errors="ignore")
    patrones = [
        r"from\s+([\w\.]+)\s+import",
        r"import\s+([\w\.]+)"
    ]
    modulos = set()
    for patron in patrones:
        for match in re.findall(patron, contenido):
            modulos.add(match.strip())  # conserva ruta completa (gui.vista_cinta)
    return modulos



def analizar_imports(root: Path):
    """Analiza todos los archivos y determina cuáles son usados"""
    todos = listar_archivos_py(root)
    usados = set()
    mapa = {}

    for archivo in todos:
        imports = extraer_imports(archivo)
        mapa[str(archivo)] = imports
        usados |= imports

    return todos, usados, mapa


def convertir_a_modulo(path: Path, root: Path):
    """Convierte un path a formato de import (backend.cinta)"""
    rel = path.relative_to(root).with_suffix("")
    return ".".join(rel.parts)


def main():
    print("🔍 Analizando imports en el proyecto...\n")
    todos, usados, mapa = analizar_imports(PROJECT_ROOT)

    modulos_presentes = {
        convertir_a_modulo(a, PROJECT_ROOT): str(a)
        for a in todos
    }

    huérfanos = []
    for modulo, archivo in modulos_presentes.items():
        nombre_base = modulo.split(".")[-1]
        if nombre_base not in usados:
            huérfanos.append(archivo)

    print("✅ Archivos usados (referenciados):")
    for modulo, archivo in modulos_presentes.items():
        if archivo not in huérfanos:
            print(f"   • {archivo}")

    print("\n⚠️ Archivos huérfanos (no importados por nadie):")
    for archivo in huérfanos:
        print(f"   • {archivo}")

    print("\n🧹 Revisa los huérfanos antes de borrar (por seguridad).")


if __name__ == "__main__":
    main()
