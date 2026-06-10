import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "modulos"))

import conocimiento
import parser
import acciones
import aprendizaje

def mostrar_acciones(nombre_app):
    accs = conocimiento.get_acciones(nombre_app)
    if not accs:
        print("No hay acciones registradas para esta app.")
        return accs
    print(f"\nAcciones disponibles para '{nombre_app}':")
    for nombre, info in accs.items():
        arg = " [necesita texto]" if info.get("necesita_argumento") else ""
        print(f"  {nombre}{arg} — {info.get('descripcion', '')}")
    return accs

def main():
    conocimiento.cargar()
    print("Asistente iniciado. Escribí 'ayuda' para ver los comandos.")

    while True:
        try:
            texto = input("\n> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nSaliendo...")
            break

        if not texto:
            continue

        if texto.lower() == "salir":
            print("Saliendo...")
            break

        if texto.lower() == "ayuda":
            parser.mostrar_formato()
            print("\nApps conocidas:", ", ".join(conocimiento.listar_apps()))
            continue

        if texto.lower() == "apps":
            print("Apps conocidas:", ", ".join(conocimiento.listar_apps()))
            continue

        if texto.lower().startswith("borrar:"):
            partes = [p.strip() for p in texto.split(":")]
            if len(partes) < 3:
                print("Formato: borrar: app: accion")
                continue
            app_b, accion_b = partes[1].lower(), partes[2].lower()
            if conocimiento.eliminar_accion(app_b, accion_b):
                print(f"Acción '{accion_b}' eliminada de '{app_b}'.")
            else:
                print(f"No encontré '{accion_b}' en '{app_b}'.")
            continue

        cmd = parser.parsear(texto)
        nombre_app = cmd["app"]
        nombre_accion = cmd["accion"]
        argumento = cmd["argumento"]

        if not conocimiento.app_existe(nombre_app):
            print(f"No conozco '{nombre_app}'.")
            resp = input("¿Querés registrarla ahora? s/n: ").strip().lower()
            if resp == "s":
                nombre_app = aprendizaje.registrar_app_nueva() or nombre_app
            else:
                continue

        app_info = conocimiento.get_app(nombre_app)

        if nombre_accion is None:
            mostrar_acciones(nombre_app)
            continue

        accs = conocimiento.get_acciones(nombre_app)

        if nombre_accion not in accs:
            print(f"No conozco la acción '{nombre_accion}' para '{nombre_app}'.")
            resp = input("¿Querés enseñármela? s/n: ").strip().lower()
            if resp == "s":
                ventana_abierta = _asegurar_app_abierta(nombre_app, app_info)
                aprendizaje.registrar_accion_nueva(nombre_app)
            continue

        accion = accs[nombre_accion]

        if accion.get("necesita_argumento") and not argumento:
            argumento = input(f"¿Qué texto querés usar para '{nombre_accion}'?: ").strip()

        ventana_abierta = _asegurar_app_abierta(nombre_app, app_info)
        if not ventana_abierta:
            print(f"No se pudo abrir '{nombre_app}'.")
            continue

        print(f"Ejecutando: {accion.get('descripcion', nombre_accion)}...")
        acciones.ejecutar(accion, nombre_app, argumento)

def _asegurar_app_abierta(nombre_app, app_info):
    import detector
    ventana = detector.buscar_ventana(nombre_app)
    if ventana:
        return True
    print(f"Abriendo '{nombre_app}'...")
    return acciones.lanzar(app_info)

if __name__ == "__main__":
    main()
