from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
import urllib.parse
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from bs4 import BeautifulSoup
import time
import winsound
import os
import requests

class DGTWhatsAppBot:
    def __init__(self, numero_whatsapp, dni, fecha_examen, fecha_nacimiento, permiso):
        self.numero_whatsapp = numero_whatsapp
        self.dni = dni
        self.fecha_examen = fecha_examen
        self.fecha_nacimiento = fecha_nacimiento
        self.permiso = permiso
        self.url_dgt = "https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces"
        self.download_dir = os.path.abspath("descargas")
        self.perfil_chrome = os.path.abspath("chrome_profile")
        self.driver = None
        self.mensaje = ""
        self.pdf_path = None

        # Claves DGT completas (resumen para simplificar el ejemplo)
        self.CLAVES_DGT = {
            "1.1": "Generales.",
            "1.2": "Específicas.",
            "2.1": "Asiento.",
            "2.2": "Espejos.",
            "2.3": "Cinturón.",
            "2.4": "Casco.",
            "2.5": "Tacógrafo.",
            "2.6": "Otros.",
            "3.1": "Observación al incorporarse.",
            "3.2": "Señalización al incorporarse.",
            "3.3": "Ejecución de la incorporación.",
            "4.1": "Carril adecuado.",
            "4.2": "Separación frontal.",
            "4.3": "Separación lateral.",
            "4.4": "Velocidad adaptada tráfico/vía.",
            "4.5": "Velocidades máximas.",
            "4.6": "Observación en progresión.",
            "5.1": "Observación en desplazamiento lateral.",
            "5.2": "Señalización en desplazamiento lateral.",
            "5.3": "Ejecución en desplazamiento lateral.",
            "6.1": "Posición respecto vehículo precedente.",
            "6.2": "Velocidad al adelantar.",
            "6.3": "Observación/valoración adelantamiento.",
            "6.4.1": "Observación en desplazamiento lateral (adelantamiento).",
            "6.4.2": "Señalización en desplazamiento lateral (adelantamiento).",
            "6.4.3": "Ejecución desplazamiento lateral (adelantamiento).",
            "6.5": "Permitir el adelantamiento.",
            "6.6": "Adelantar por la derecha.",
            "7.1": "Observación en intersección.",
            "7.2": "Señalización en intersección.",
            "7.3": "Posición en intersección.",
            "7.4": "Velocidad en intersección.",
            "7.5": "Detención en intersección.",
            "7.6": "Reanudación en intersección.",
            "8.1": "Observación/cambio de sentido.",
            "8.2": "Señalización en cambio de sentido.",
            "8.3": "Selección lugar cambio sentido.",
            "8.4": "Ejecución cambio sentido.",
            "9.1": "Observación parada/estacionamiento.",
            "9.2": "Señalización parada/estacionamiento.",
            "9.3": "Selección lugar parada/estacionamiento.",
            "9.4": "Ejecución parada/estacionamiento.",
            "11.1": "Obediencia agentes.",
            "11.2": "Obediencia balizamientos.",
            "11.3": "Obediencia semáforos.",
            "11.4": "Obediencia señales verticales.",
            "11.5.1": "Marcas blancas longitudinales.",
            "11.5.2": "Marcas blancas transversales.",
            "11.5.3": "Señales horizontales circulación.",
            "11.5.4": "Otras marcas blancas.",
            "11.5.5": "Marcas de otros colores.",
            "12.1": "Mandos de luces.",
            "12.2": "Posición de luces.",
            "12.3": "Luces de cruce.",
            "12.4": "Luces de carretera.",
            "12.5": "Antinieblas.",
            "12.6": "Luces de emergencia.",
            "13.1.1": "Puesta en marcha.",
            "13.1.2": "Embrague.",
            "13.1.3": "Freno de servicio.",
            "13.1.4": "Acelerador.",
            "13.1.5": "Caja de velocidades.",
            "13.1.6": "Freno de estacionamiento.",
            "13.1.7": "Volante.",
            "13.1.8": "Conducción eficiente.",
            "13.2.1": "Embrague y freno combinados.",
            "13.2.2": "Embrague y acelerador combinados.",
            "13.2.3": "Embrague y caja de velocidades.",
            "13.2.4": "Embrague y dirección.",
            "13.2.5": "Freno y dirección.",
            "13.2.6": "Acelerador y caja de velocidades.",
            "14.1": "Limpia/lavaparabrisas.",
            "14.2": "Señales acústicas.",
            "14.3": "Accesorios de seguridad.",
            "14.4": "Accesorios de visibilidad.",
            "15.1.1": "Accidente.",
            "15.1.2": "Maniobra evasiva.",
            "15.1.3": "Falta de visibilidad.",
            "15.1.4": "Pérdida de dominio.",
            "15.1.5": "Caída motocicleta.",
            "15.1.6": "Intervención del profesor.",
            "15.2": "Subirse al bordillo.",
            "15.3": "No seguir indicaciones del examinador."
        }
        os.makedirs(self.download_dir, exist_ok=True)
        self.setup_whatsapp_session()
        self.setup_driver()

    def intro(self):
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
        for nota, duracion in melodia:
            freq = NOTAS[nota]
            if freq == 0:
                time.sleep(duracion / 1000)
            else:
                winsound.Beep(freq, duracion)
                time.sleep(0.04)

    def setup_whatsapp_session(self):
        if not os.path.exists(self.perfil_chrome):
            print("🔑 Iniciando sesión en WhatsApp Web para guardar sesión...")
            os.makedirs(self.perfil_chrome, exist_ok=True)
            temp_options = Options()
            temp_options.add_argument(f"--user-data-dir={self.perfil_chrome}")
            temp_driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=temp_options)
            temp_driver.get("https://web.whatsapp.com")
            print("📲 Escanea el código QR con tu teléfono.")
            input("Presiona ENTER una vez hayas iniciado sesión...")
            temp_driver.quit()
            print("✅ Sesión guardada.")

    def setup_driver(self):
        self.options = Options()
        self.options.add_argument("--headless=new")
        self.options.add_argument("--no-sandbox")
        self.options.add_argument("--disable-dev-shm-usage")
        self.options.add_argument(f"--user-data-dir={self.perfil_chrome}")
        prefs = {
            "download.default_directory": self.download_dir,
            "plugins.always_open_pdf_externally": True,
            "download.prompt_for_download": False,
            "download.directory_upgrade": True
        }
        self.options.add_experimental_option("prefs", prefs)
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=self.options)

    def consultar_nota(self):
        self.driver.execute_script(f"window.open('{self.url_dgt}', '_blank');")
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)

        self.driver.find_element(By.NAME, "formularioBusquedaNotas:nifnie").send_keys(self.dni)
        self.driver.find_element(By.NAME, "formularioBusquedaNotas:fechaExamen").send_keys(self.fecha_examen)
        self.driver.find_element(By.NAME, "formularioBusquedaNotas:clasepermiso").send_keys(self.permiso)
        self.driver.find_element(By.NAME, "formularioBusquedaNotas:fechaNacimiento").send_keys(self.fecha_nacimiento)
        self.driver.find_element(By.NAME, "formularioBusquedaNotas:j_id51").click()
        time.sleep(5)

        html = self.driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        if "No hay ningún registro" in html:
            print("❌ Aún no hay nota.")
            winsound.Beep(1000, 500)
            return False

        try:
            calificacion = soup.find(id="formularioResultadoNotas:j_id38:0:j_id70").get_text(strip=True)
        except:
            calificacion = "DESCONOCIDO"

        tabla = soup.find("table", {"id": lambda x: x and "tablaRegistros" in x})
        claves = {"Eliminatorias": [], "Deficientes": [], "Leves": []}
        if tabla:
            fila = tabla.find("tr", class_="resultadoImpar")
            datos = [td.get_text(strip=True) for td in fila.find_all("td")]
            categorias = ["Eliminatorias", "Deficientes", "Leves"]
            for cat, val in zip(categorias, datos):
                claves[cat] = [p.strip() for p in val.split("-") if p.strip() and p.strip() != "0"]

        self.mensaje = f"\n📋 Calificación: {calificacion}\n"
        for categoria in categorias:
            self.mensaje += f"\n{categoria.upper()} ({len(claves[categoria])}):"
            if claves[categoria]:
                for clave in claves[categoria]:
                    descripcion = self.CLAVES_DGT.get(clave, "Descripción no disponible")
                    self.mensaje += f"\n  ➔ {clave}: {descripcion}"
            else:
                self.mensaje += "\n  - Ninguna"

        if calificacion.upper() == "APTO":
            self.mensaje += "\n\n🟢 Has sido calificado como **APTO**. Pásate por tu autoescuela a recoger la L y recuerda imprimir la autorización provisional."
        else:
            self.mensaje += "\n\n🔴 Has sido calificado como **NO APTO**. Consulta con tu autoescuela para repetir el examen."

        print(self.mensaje)
        self.descargar_pdf()
        return True

    def descargar_pdf(self):
        try:
            # Dispara la descarga
            self.driver.find_element(By.NAME, "formularioResultadoNotas:j_id182").click()
            print("⏬ Intentando descargar el PDF...")
            time.sleep(10)

            # Listar sólo los PDFs descargados
            pdfs = [os.path.join(self.download_dir, f)
                    for f in os.listdir(self.download_dir)
                    if f.lower().endswith(".pdf")]
            if not pdfs:
                print("⚠️ No se detectó ningún PDF descargado.")
                return

            # Elegir el más reciente
            latest_pdf = max(pdfs, key=os.path.getmtime)

            # Nuevo nombre: <dni>_<permiso>.pdf
            nuevo_nombre = f"{self.dni}_{self.permiso}.pdf"
            nuevo_path = os.path.join(self.download_dir, nuevo_nombre)

            # Si ya existiera, lo eliminamos para evitar errores de rename
            if os.path.exists(nuevo_path):
                os.remove(nuevo_path)

            os.rename(latest_pdf, nuevo_path)
            self.pdf_path = nuevo_path
            print(f"✅ PDF renombrado y guardado como: {self.pdf_path}")

        except Exception as e:
            print(f"⚠️ Error al descargar o renombrar el PDF: {e}")
        return
    
    def obtener_link_descarga(self):
        """Sube el PDF al servidor y devuelve la URL de descarga."""
        url = "jordiserrano.me" # Aquí debes poner tu servidor si es que quieres y tienes
        path = "/dgt/"
        file = "index.php"
        url_api = f"https://{url}{path}{file}"
        with open(self.pdf_path, 'rb') as f:
            r = requests.post(url_api, files={'file': f})
        r.raise_for_status()
        data = r.json()
        if not data.get('success'):
            raise RuntimeError(f"Error upload: {data.get('error')}")
        return data['link']

    def enviar_whatsapp(self):
        try:
            self.driver.switch_to.window(self.driver.window_handles[0])
            numero = self.numero_whatsapp.replace("+", "").replace(" ", "")
            if self.pdf_path:
                try:
                    link = self.obtener_link_descarga()
                    # Añadimos al mensaje principal
                    self.mensaje += f"\n\n🔗 Descarga tu autorización provisional aquí:\n{link}"
                except Exception as e:
                    print(f"⚠️ Fallo al obtener link de descarga: {e}")
            texto = urllib.parse.quote(self.mensaje)
            self.driver.get(f"https://web.whatsapp.com/send?phone={numero}&text={texto}&app_absent=0")

            wait = WebDriverWait(self.driver, 30)
            # Espera al input editable
            input_box = wait.until(EC.presence_of_element_located((
                By.CSS_SELECTOR, "div[contenteditable='true']"
            )))

            time.sleep(5) 
            self.driver.execute_script('document.querySelectorAll("#main > footer > div > div > span > div > div > div button")[2].click();')
            time.sleep(5) 
            
            print("📤 Mensaje de texto enviado correctamente.")
            return True
        except Exception as e:
            print(f"⚠️ Error al enviar mensaje de WhatsApp: {e}")
            return False


        

    def cerrar(self):
        self.driver.quit()


if __name__ == "__main__":
    contador = 0
    while contador < 69120:
        bot = DGTWhatsAppBot(
            numero_whatsapp="+346000000000",
            dni="30000000X",
            fecha_examen="25/07/2025",
            fecha_nacimiento="01/01/1999",
            permiso="B"
        )

        if bot.consultar_nota():
            bot.intro()
            bot.enviar_whatsapp()
        contador += 1
        print(f"🔁 Ciclo {contador} completado. Reiniciando en 5 minutos...")
        contador = 0
    while contador < 69120:
        bot.cerrar()
        time.sleep(300)  # Esperar un 5 minutos
