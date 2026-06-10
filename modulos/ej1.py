import subprocess
import webbrowser

programas = {
    "calculadora": ("app", "calc.exe"),
    "bloque de notas": ("app", "notepad.exe"),
    "chrome": ("app", "chrome.exe"),
    "explorador de archivos": ("app", "explorer.exe"),
    "claude": ("web", "https://claude.ai"),
    "chatgpt": ("web", "https://chat.openai.com"),
    "youtube": ("web", "https://www.youtube.com")
}

while True:
    print("\nProgramas disponibles:")

    for nombre in programas:
        print("-", nombre)

    programa = input(
        "\nIngrese un programa (o 'salir'): "
    ).lower().strip()

    if programa == "salir":
        print("Saliendo del programa...")
        break

    elif programa not in programas:
        print("Programa no reconocido.")
        continue

    try:
        tipo, destino = programas[programa]

        if tipo == "web":
            webbrowser.open(destino)
        else:
            subprocess.Popen(destino)

        print(f"{programa} abierto correctamente.")

    except Exception as e:
        print(f"Error al abrir el programa: {e}")