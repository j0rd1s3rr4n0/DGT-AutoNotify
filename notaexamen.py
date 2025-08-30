from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import json
import requests
import time
import winsound


def intro():
    # Notas necesarias
    NOTAS = {
        "A4": 440, "B4": 494, "C5": 523, "D5": 587,
        "E5": 659, "F5": 698, "G5": 784, "A5": 880,
        "PAUSA": 0
    }

    melodia = [
        ("E5", 150), ("D5", 150), ("C5", 150), ("D5", 150),
        ("E5", 150), ("E5", 150), ("E5", 300), ("PAUSA", 100),
        ("D5", 150), ("D5", 150), ("D5", 300), ("PAUSA", 100),
        ("E5", 150), ("G5", 150), ("G5", 300), ("PAUSA", 200),

        ("E5", 150), ("D5", 150), ("C5", 150), ("D5", 150),
        ("E5", 150), ("E5", 150), ("E5", 300), ("PAUSA", 100),
        ("D5", 150), ("D5", 150), ("E5", 150), ("D5", 150),
        ("C5", 600), ("PAUSA", 300)
    ]

    # Espacio entre notas
    espacio = 0.04

    # Reproducir
    for nota, duracion in melodia:
        freq = NOTAS[nota]
        if freq == 0:
            time.sleep(duracion / 1000)
        else:
            winsound.Beep(freq, duracion)
            time.sleep(espacio)

debug = False
NotasSubidas = True
Beep = True

# Opciones para headless mode
options = Options()
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

intentos = 0




while NotasSubidas:
    # Iniciar navegador
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    # Visitar la web (corrige la URL si es diferente)
    url = "https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces"
    driver.get(url)

    # Espera un poco si la página carga lento
    driver.implicitly_wait(5)

    # Obtener cookies
    cookies = driver.get_cookies()
    if debug:
        print("\n🍪 Cookies:")
        print(json.dumps(cookies, indent=2))

    # Obtener localStorage
    local_storage = driver.execute_script("return {...localStorage};")
    if debug:
        print("\n📦 LocalStorage:")
        print(json.dumps(local_storage, indent=2))

    # Obtener sessionStorage
    session_storage = driver.execute_script("return {...sessionStorage};")
    if debug:
        print("\n📦 SessionStorage:")
        print(json.dumps(session_storage, indent=2))


    # Buscar el input hidden con name "javax.faces.ViewState"
    view_state_element = driver.find_element(By.NAME, "javax.faces.ViewState")
    ViewState = view_state_element.get_attribute("value")

    if debug:
        print("🧪 ViewState:", ViewState)

    # Obtención de info encesaria:
    dtCookie = next((cookie for cookie in cookies if cookie['name'] == 'dtCookie'), None)
    dtCookie = dtCookie['value']
    if debug:
        print(" dtCookie: ", dtCookie)
    driver.quit()

    headers = {
        "Host": "sedeclave.dgt.gob.es",
        "Cache-Control": "max-age=0",
        "Sec-Ch-Ua": '"Chromium";v="135", "Not-A.Brand";v="8"',
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": '"Windows"',
        "Accept-Language": "es-ES,es;q=0.9",
        "Origin": "https://sedeclave.dgt.gob.es",
        "Content-Type": "application/x-www-form-urlencoded",
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "Sec-Fetch-Site": "same-origin",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-User": "?1",
        "Sec-Fetch-Dest": "document",
        "Referer": "https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces",
        "Accept-Encoding": "gzip, deflate, br",
        "Priority": "u=0, i",
        "Connection": "keep-alive"
    }
    cookies = {
        "dtCookie": f"{dtCookie}"
    }
    dni = "123456789A"                                  # 123456789A
    fecha_examen     = "01/02/2030".replace("/","%2F") # 01/02/2030
    fecha_nacimiento = "01/02/2030".replace("/","%2F") # 01/02/2030
    permiso = "B"
    raw = f"formularioBusquedaNotas=formularioBusquedaNotas"+f"&formularioBusquedaNotas%3Anifnie={dni}"+f"&formularioBusquedaNotas%3AfechaExamen={fecha_examen}"+f"&formularioBusquedaNotas%3Aclasepermiso={permiso}"+f"&formularioBusquedaNotas%3AfechaNacimiento={fecha_nacimiento}"+f"&formularioBusquedaNotas%3Ahoneypot="+f"&formularioBusquedaNotas%3Aj_id51=Buscar"+f"&javax.faces.ViewState={ViewState}"
    if debug:
        print(raw)

    response = requests.post(url, headers=headers, cookies=cookies, data=raw)
    if debug:
        print("Código de estado:", response.status_code)
    if("No hay ning&uacute;n registro para los datos introducidos" in response.text):
        print(response.text)
        winsound.Beep(1000, 500)
        time.sleep(1)
    else:
        print("Ya está la nota")
        print(response.text)
        while Beep:
            intro()
    time.sleep(60)

    intentos +=1
    if intentos == 5760:
        print("[*] Busqueda de Carné Fallida trás búsqueda de 4 días")
        break
