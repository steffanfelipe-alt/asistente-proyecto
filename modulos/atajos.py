ATAJOS_UNIVERSALES = {
    "copiar":         {"metodo": "hotkey", "valor": ["ctrl", "c"], "descripcion": "Copiar"},
    "pegar":          {"metodo": "hotkey", "valor": ["ctrl", "v"], "descripcion": "Pegar"},
    "deshacer":       {"metodo": "hotkey", "valor": ["ctrl", "z"], "descripcion": "Deshacer"},
    "guardar":        {"metodo": "hotkey", "valor": ["ctrl", "s"], "descripcion": "Guardar"},
}

ATAJOS_POR_TIPO = {
    "navegador": {
        "nueva_pestana":  {"metodo": "hotkey", "valor": ["ctrl", "t"],       "descripcion": "Nueva pestaña"},
        "cerrar_pestana": {"metodo": "hotkey", "valor": ["ctrl", "w"],       "descripcion": "Cerrar pestaña"},
        "barra_url":      {"metodo": "hotkey", "valor": ["ctrl", "l"],       "descripcion": "Ir a la barra de URL"},
        "recargar":       {"metodo": "hotkey", "valor": ["ctrl", "r"],       "descripcion": "Recargar página"},
        "atras":          {"metodo": "hotkey", "valor": ["alt", "left"],     "descripcion": "Volver atrás"},
    },
    "editor": {
        "seleccionar_todo": {"metodo": "hotkey", "valor": ["ctrl", "a"],          "descripcion": "Seleccionar todo"},
        "buscar":           {"metodo": "hotkey", "valor": ["ctrl", "f"],          "descripcion": "Buscar en el documento"},
        "guardar_como":     {"metodo": "hotkey", "valor": ["ctrl", "shift", "s"], "descripcion": "Guardar como"},
    },
    "explorador": {
        "nueva_carpeta":  {"metodo": "hotkey", "valor": ["ctrl", "shift", "n"], "descripcion": "Nueva carpeta"},
        "propiedades":    {"metodo": "hotkey", "valor": ["alt", "enter"],       "descripcion": "Ver propiedades"},
        "barra_ruta":     {"metodo": "hotkey", "valor": ["alt", "d"],           "descripcion": "Ir a la barra de ruta"},
    },
}

def get_atajos(tipo_app):
    resultado = dict(ATAJOS_UNIVERSALES)
    if tipo_app in ATAJOS_POR_TIPO:
        resultado.update(ATAJOS_POR_TIPO[tipo_app])
    return resultado
