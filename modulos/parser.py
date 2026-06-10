def parsear(texto):
    partes = [p.strip() for p in texto.split(":")]

    if len(partes) == 1:
        return {"app": partes[0].lower(), "accion": None, "argumento": None}

    if len(partes) == 2:
        return {"app": partes[0].lower(), "accion": partes[1].lower(), "argumento": None}

    return {
        "app": partes[0].lower(),
        "accion": partes[1].lower(),
        "argumento": ":".join(partes[2:])
    }

def mostrar_formato():
    print("\nFormato de comandos:")
    print("  app: accion              → ej: youtube: pausar")
    print("  app: accion: argumento   → ej: youtube: buscar_video: lo que sea")
    print("  app                      → muestra acciones disponibles de la app")
    print("  ayuda                    → muestra este mensaje")
    print("  borrar: app: accion      → elimina una acción grabada")
    print("  salir                    → cierra el asistente")
