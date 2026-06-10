import time
import conocimiento
from pynput import mouse

def registrar_app_nueva():
    print("\n--- Registrar nueva app ---")
    nombre = input("¿Cómo se llama la app?: ").strip().lower()
    if not nombre:
        print("Cancelado.")
        return None

    print("¿Es una app instalada o una web?")
    print("  1. App instalada (ej: spotify.exe)")
    print("  2. Web (ej: https://spotify.com)")
    tipo_eleccion = input("> ").strip()
    tipo = "app" if tipo_eleccion == "1" else "web"

    if tipo == "app":
        ejecutable = input("¿Cuál es el nombre del ejecutable? (ej: spotify.exe): ").strip()
    else:
        ejecutable = input("¿Cuál es la URL? (ej: https://spotify.com): ").strip()

    try:
        espera = int(input("¿Cuántos segundos tarda en cargar? (ej: 3): ").strip())
    except ValueError:
        espera = 2

    conocimiento.registrar_app(nombre, tipo, ejecutable, espera)
    print(f"App '{nombre}' registrada.")
    return nombre

def registrar_accion_nueva(nombre_app):
    print(f"\n--- Registrar nueva acción para '{nombre_app}' ---")
    nombre_accion = input("¿Cómo se llama esta acción?: ").strip().lower()
    if not nombre_accion:
        print("Cancelado.")
        return

    necesita_arg = input("¿Esta acción necesita texto? (ej: buscar, escribir) s/n: ").strip().lower() == "s"
    descripcion = input("Descripción breve (opcional): ").strip()

    print("\nAhora hacé click en el elemento que querés grabar.")
    print("Tenés 5 segundos para cambiar a la ventana correcta...")
    time.sleep(5)

    coords = {"x": None, "y": None}

    def on_click(x, y, button, pressed):
        if pressed:
            coords["x"] = x
            coords["y"] = y
            return False

    with mouse.Listener(on_click=on_click) as listener:
        listener.join()

    x, y = coords["x"], coords["y"]
    print(f"Click capturado en ({x}, {y})")

    nombre_elemento = _intentar_elemento(x, y)

    if nombre_elemento:
        accion = {
            "metodo": "elemento",
            "x": x,
            "y": y,
            "nombre_elemento": nombre_elemento,
            "necesita_argumento": necesita_arg,
            "descripcion": descripcion or f"Grabada por el usuario (elemento: {nombre_elemento})"
        }
        print(f"Elemento detectado: '{nombre_elemento}'")
    else:
        accion = {
            "metodo": "coordenadas",
            "x": x,
            "y": y,
            "necesita_argumento": necesita_arg,
            "descripcion": descripcion or "Grabada por el usuario (coordenadas)"
        }

    conocimiento.agregar_accion(nombre_app, nombre_accion, accion)
    print(f"Acción '{nombre_accion}' guardada.")

def _intentar_elemento(x, y):
    try:
        import pywinauto
        elem = pywinauto.Desktop(backend="uia").from_point(x, y)
        return elem.window_text() or None
    except Exception:
        return None
