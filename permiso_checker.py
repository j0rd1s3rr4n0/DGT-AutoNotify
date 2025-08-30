import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import threading
import time
import winsound
import requests
import json
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime, timedelta

# Estados globales
running = False
beep_loop = False
intentos = 0
inicio = None
ultimo_status_code = 200

def intro():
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
    espacio = 0.04
    for nota, duracion in melodia:
        if not beep_loop:
            break
        freq = NOTAS[nota]
        if freq == 0:
            time.sleep(duracion / 1000)
        else:
            winsound.Beep(freq, duracion)
            time.sleep(espacio)

def human_status(code):
    if code == 200:
        return "OK - Respuesta correcta"
    elif code == 404:
        return "No encontrado"
    elif code == 500:
        return "Error interno del servidor"
    else:
        return f"Código {code}"

def mostrar_error():
    global ultimo_status_code
    mensaje = (
        f"Han pasado 4 días y no se ha recibido un código 200.\n\n"
        f"Último estado: {human_status(ultimo_status_code)}.\n\n"
        "Esto puede deberse a que estás usando una VPN o proxy, o que tu firewall impide la conexión con los servidores de la DGT.\n\n"
        "El programa se detendrá para evitar más intentos."
    )
    messagebox.showerror("Error de conexión", mensaje)
    stop_program()

def check_dgt():
    global running, beep_loop, intentos, inicio, ultimo_status_code
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    while running:
        if inicio is None:
            inicio = datetime.now()

        if datetime.now() - inicio > timedelta(days=4) and ultimo_status_code != 200:
            mostrar_error()
            return

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.get("https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces")
        driver.implicitly_wait(5)

        status_label.config(text="Obteniendo ViewState...")
        view_state_element = driver.find_element(By.NAME, "javax.faces.ViewState")
        view_state = view_state_element.get_attribute("value")

        cookies = driver.get_cookies()
        dtCookie = next((cookie for cookie in cookies if cookie['name'] == 'dtCookie'), None)['value']
        driver.quit()

        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "Referer": "https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces",
            "User-Agent": "Mozilla/5.0"
        }

        dni = entry_dni.get()
        fecha_examen = entry_fecha_examen.get_date().strftime("%d%%2F%m%%2F%Y")
        fecha_nacimiento = entry_fecha_nacimiento.get_date().strftime("%d%%2F%m%%2F%Y")
        permiso = combo_permiso.get()

        raw = (
            f"formularioBusquedaNotas=formularioBusquedaNotas"
            f"&formularioBusquedaNotas%3Anifnie={dni}"
            f"&formularioBusquedaNotas%3AfechaExamen={fecha_examen}"
            f"&formularioBusquedaNotas%3Aclasepermiso={permiso}"
            f"&formularioBusquedaNotas%3AfechaNacimiento={fecha_nacimiento}"
            f"&formularioBusquedaNotas%3Ahoneypot="
            f"&formularioBusquedaNotas%3Aj_id51=Buscar"
            f"&javax.faces.ViewState={view_state}"
        )

        response = requests.post(
            "https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces",
            headers=headers,
            cookies={"dtCookie": dtCookie},
            data=raw
        )

        ultimo_status_code = response.status_code
        intentos += 1
        progreso_var.set((intentos % 60) * (100 // 60))

        status_label.config(text=f"Intento {intentos} - Estado: {human_status(response.status_code)}\nIniciado: {inicio.strftime('%H:%M:%S')} - Ahora: {datetime.now().strftime('%H:%M:%S')}")

        if "No hay ning&uacute;n registro para los datos introducidos" not in response.text:
            beep_loop = True
            intro()
        else:
            time.sleep(60)

# Interfaz gráfica mejorada
root = tk.Tk()
root.title("DGT Notas Checker")
root.geometry("520x500")
root.configure(bg="#2c2f33")

style = ttk.Style()
style.theme_use("clam")
style.configure("TLabel", background="#2c2f33", foreground="white", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
style.configure("TCombobox", padding=4)
style.configure("TEntry", padding=4)

frame_form = ttk.Frame(root)
frame_form.grid(row=0, column=0, columnspan=2, padx=20, pady=15, sticky="nsew")

for i in range(4):
    frame_form.grid_rowconfigure(i, weight=1)
    frame_form.grid_columnconfigure(i, weight=1)

# Entradas
ttk.Label(frame_form, text="DNI").grid(row=0, column=0, sticky="e", padx=5, pady=5)
entry_dni = ttk.Entry(frame_form)
entry_dni.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

# Fechas con DateEntry
ttk.Label(frame_form, text="Fecha Examen").grid(row=1, column=0, sticky="e", padx=5, pady=5)
entry_fecha_examen = DateEntry(frame_form, date_pattern='dd/mm/yyyy')
entry_fecha_examen.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

ttk.Label(frame_form, text="Fecha Nacimiento").grid(row=2, column=0, sticky="e", padx=5, pady=5)
entry_fecha_nacimiento = DateEntry(frame_form, date_pattern='dd/mm/yyyy')
entry_fecha_nacimiento.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

# Permiso
ttk.Label(frame_form, text="Permiso").grid(row=3, column=0, sticky="e", padx=5, pady=5)
combo_permiso = ttk.Combobox(frame_form, values=[
    "", "A", "AM", "AML", "A1", "A2", "B", "EB", "B96", "C", "EC",
    "C1", "EC1", "D", "ED", "D1", "ED1", "LCC", "LCM", "LVA",
    "BC", "CI", "CX1", "C7", "RPV"
])
combo_permiso.grid(row=3, column=1, padx=5, pady=5, sticky="ew")
combo_permiso.current(6)

# Botones
frame_buttons = ttk.Frame(root)
frame_buttons.grid(row=1, column=0, columnspan=2, pady=10)

def start_program():
    global running, intentos, inicio
    if not running:
        running = True
        intentos = 0
        inicio = None
        threading.Thread(target=check_dgt, daemon=True).start()

def stop_program():
    global running
    running = False

def stop_beep():
    global beep_loop
    beep_loop = False

# Sustituir botones con funciones reales
ttk.Button(frame_buttons, text="Iniciar", command=start_program).grid(row=0, column=0, padx=10)
ttk.Button(frame_buttons, text="Detener", command=stop_program).grid(row=0, column=1, padx=10)
ttk.Button(frame_buttons, text="Parar Beep", command=stop_beep).grid(row=0, column=2, padx=10)

# Estado y progreso
status_label = ttk.Label(root, text="Estado: Inactivo")
status_label.grid(row=2, column=0, columnspan=2, pady=10)
progreso_var = tk.IntVar()
progreso_barra = ttk.Progressbar(root, variable=progreso_var, maximum=100)
progreso_barra.grid(row=3, column=0, columnspan=2, padx=20, pady=10, sticky="ew")

root.mainloop()
