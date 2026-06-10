import subprocess
import webbrowser
import time
import pyautogui
import detector

def lanzar(app_info):
    tipo = app_info["tipo"]
    ejecutable = app_info["ejecutable"]
    espera = app_info.get("espera_segundos", 2)

    try:
        if tipo == "web":
            webbrowser.open(ejecutable)
        else:
            subprocess.Popen(ejecutable)
        time.sleep(espera)
        return True
    except Exception as e:
        print(f"Error al abrir: {e}")
        return False

def ejecutar(accion, nombre_app, argumento=None):
    ventana = detector.buscar_ventana(nombre_app)
    if ventana:
        detector.activar_ventana(ventana)
        time.sleep(0.3)

    metodo = accion.get("metodo")

    if metodo == "hotkey":
        pyautogui.hotkey(*accion["valor"])
        if accion.get("necesita_argumento") and argumento:
            time.sleep(0.2)
            pyautogui.write(argumento, interval=0.05)
            pyautogui.press("enter")

    elif metodo == "coordenadas":
        pyautogui.click(accion["x"], accion["y"])
        if accion.get("necesita_argumento") and argumento:
            time.sleep(0.2)
            pyautogui.write(argumento, interval=0.05)
            pyautogui.press("enter")

    elif metodo == "url":
        url = accion["template"].replace("{argumento}", argumento or "")
        webbrowser.open(url)

    elif metodo == "elemento":
        try:
            import pywinauto
            elem = pywinauto.Desktop(backend="uia").from_point(accion["x"], accion["y"])
            if accion.get("necesita_argumento") and argumento:
                elem.type_keys(argumento)
            else:
                elem.click()
        except Exception as e:
            print(f"Error con elemento: {e}")
    else:
        print(f"Método desconocido: {metodo}")
