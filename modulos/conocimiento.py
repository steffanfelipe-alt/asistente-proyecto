import json
import os

RUTA_JSON = os.path.join(os.path.dirname(__file__), "..", "datos", "conocimiento.json")

_datos = None

def cargar():
    global _datos
    if os.path.exists(RUTA_JSON):
        with open(RUTA_JSON, "r", encoding="utf-8") as f:
            _datos = json.load(f)
    else:
        _datos = {"apps": {}, "atajos_universales": {}}
        guardar()

def guardar():
    with open(RUTA_JSON, "w", encoding="utf-8") as f:
        json.dump(_datos, f, indent=2, ensure_ascii=False)

def get_datos():
    if _datos is None:
        cargar()
    return _datos

def get_app(nombre):
    return get_datos()["apps"].get(nombre.lower())

def get_acciones(nombre_app):
    datos = get_datos()
    acciones = dict(datos.get("atajos_universales", {}))
    app = datos["apps"].get(nombre_app.lower())
    if app:
        acciones.update(app.get("acciones", {}))
    return acciones

def app_existe(nombre):
    return nombre.lower() in get_datos()["apps"]

def listar_apps():
    return list(get_datos()["apps"].keys())

def registrar_app(nombre, tipo, ejecutable, espera_segundos):
    datos = get_datos()
    datos["apps"][nombre.lower()] = {
        "tipo": tipo,
        "ejecutable": ejecutable,
        "espera_segundos": espera_segundos,
        "acciones": {}
    }
    guardar()

def eliminar_accion(nombre_app, nombre_accion):
    datos = get_datos()
    nombre_app = nombre_app.lower()
    app = datos["apps"].get(nombre_app)
    if not app:
        return False
    if nombre_accion not in app["acciones"]:
        return False
    del app["acciones"][nombre_accion]
    guardar()
    return True

def agregar_accion(nombre_app, nombre_accion, objeto_accion):
    datos = get_datos()
    nombre_app = nombre_app.lower()
    if nombre_app not in datos["apps"]:
        return False
    datos["apps"][nombre_app]["acciones"][nombre_accion] = objeto_accion
    guardar()
    return True
