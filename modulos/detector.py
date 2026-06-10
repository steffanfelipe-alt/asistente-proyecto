import pygetwindow as gw

def buscar_ventana(nombre_app):
    ventanas = gw.getAllWindows()
    nombre_lower = nombre_app.lower()

    for v in ventanas:
        if nombre_lower in v.title.lower() and v.title.strip():
            return v

    return None

def activar_ventana(ventana):
    try:
        ventana.activate()
        return True
    except Exception:
        return False
