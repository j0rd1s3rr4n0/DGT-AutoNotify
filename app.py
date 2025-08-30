from flask import Flask, request, jsonify, redirect
import os, winsound, requests, threading, logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from webdriver_manager.chrome import ChromeDriverManager
from time import sleep
from datetime import datetime

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dgt_api.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
PROFILE_DIR = os.path.abspath("chrome_profile")

# Forzar HTTP y puerto 5000
app.config['PREFERRED_URL_SCHEME'] = 'http'
app.config['SERVER_NAME'] = None  # Permite cualquier host
app.config['FORCE_HTTPS'] = False

@app.before_request
def force_http():
    """Fuerza el uso de HTTP en lugar de HTTPS"""
    if request.is_secure:
        logger.warning(f"Redirigiendo de HTTPS a HTTP: {request.url}")
        url = request.url.replace('https://', 'http://', 1)
        return redirect(url, code=301)

@app.route('/status')
def status():
    logger.info("Status endpoint consultado")
    return jsonify({"status":"online","message":"API DGT lista","timestamp":datetime.now().isoformat(),"port":5000,"protocol":"http"})

@app.route('/enviar', methods=['POST'])
def enviar():
    start_time = datetime.now()
    client_ip = request.environ.get('HTTP_X_FORWARDED_FOR', request.remote_addr)
    logger.info(f"Nueva solicitud de envío desde IP: {client_ip}")
    
    try:
        logger.info(f"Headers recibidos: {dict(request.headers)}")
        logger.info(f"Raw data: {request.data}")
        data = request.get_json(force=True, silent=False)
        logger.info(f"JSON recibido correctamente para DNI: {data.get('dni', 'NO_DNI')}")
    except Exception as e:
        logger.error(f"Error leyendo JSON desde {client_ip}: {e}")
        return jsonify({"resultado":"ERROR","mensaje":"JSON inválido"}), 400

    required = ['numero', 'dni', 'fecha_examen', 'fecha_nacimiento', 'permiso']
    missing = [k for k in required if k not in data]
    if missing:
        logger.warning(f"Parámetros faltantes desde {client_ip}: {missing}")
        return jsonify({"resultado": "ERROR", "mensaje": f"Faltan parámetros: {missing}"}), 400

    logger.info(f"Iniciando proceso para DNI: {data['dni']}, Permiso: {data['permiso']}")
    result = {}

    def background_task():
        bot = None
        try:
            logger.info(f"Creando bot para DNI: {data['dni']}")
            bot = DGTWhatsAppBot(
                numero_whatsapp=data['numero'],
                dni=data['dni'],
                fecha_examen=data['fecha_examen'],
                fecha_nacimiento=data['fecha_nacimiento'],
                permiso=data['permiso']
            )
            logger.info(f"Bot creado, consultando nota para {data['dni']}")
            success = bot.consultar_nota()
            bot.intro()
            if success:
                logger.info(f"Nota encontrada para {data['dni']}, enviando WhatsApp a {data['numero']}")
                sent = bot.enviar_whatsapp()
                result['resultado'] = "APTO" if sent else "ERROR_WHATS"
                logger.info(f"WhatsApp {'enviado' if sent else 'falló'} para {data['dni']}")
            else:
                logger.info(f"No hay nota disponible aún para {data['dni']}")
                result['resultado'] = "NO_APTO"
            result['mensaje'] = bot.mensaje
        except Exception as e:
            logger.error(f"Error en proceso para {data['dni']}: {str(e)}")
            result['resultado'] = "ERROR"
            result['mensaje'] = str(e)
        finally:
            if bot:
                logger.info(f"Cerrando bot para {data['dni']}")
                bot.cerrar()

    t = threading.Thread(target=background_task, daemon=True)
    t.start()
    logger.info(f"Hilo iniciado para {data['dni']}, esperando hasta 300 segundos...")
    t.join(timeout=300)  # espera hasta 300 segundos

    duration = (datetime.now() - start_time).total_seconds()
    
    if not result:
        logger.warning(f"Timeout o proceso incompleto para {data['dni']} después de {duration:.2f}s")
        return jsonify({"resultado":"EN_PROCESO","mensaje":"Tiempo excedido o proceso en segundo plano"}), 202

    logger.info(f"Proceso completado para {data['dni']} en {duration:.2f}s - Resultado: {result.get('resultado')}")
    return jsonify(result), 200

class DGTWhatsAppBot:
    CLAVES_DGT = {
        "1.1": "Generales.", "1.2": "Específicas.", "2.1": "Asiento.", "2.2": "Espejos.",
        "2.3": "Cinturón.", "2.4": "Casco.", "2.5": "Tacógrafo.", "2.6": "Otros.",
        "3.1": "Observación al incorporarse.", "3.2": "Señalización al incorporarse.",
        "3.3": "Ejecución de la incorporación.", "4.1": "Carril adecuado.",
        "4.2": "Separación frontal.", "4.3": "Separación lateral.",
        "4.4": "Velocidad adaptada tráfico/vía.", "4.5": "Velocidades máximas.",
        "4.6": "Observación en progresión.", "5.1": "Observación en desplazamiento lateral.",
        "5.2": "Señalización en desplazamiento lateral.", "5.3": "Ejecución en desplazamiento lateral.",
        "6.1": "Posición respecto vehículo precedente.", "6.2": "Velocidad al adelantar.",
        "6.3": "Observación/valoración adelantamiento.",
        "6.4.1": "Observación desplazamiento lateral (adelantamiento).",
        "6.4.2": "Señalización desplazamiento lateral (adelantamiento).",
        "6.4.3": "Ejecución desplazamiento lateral (adelantamiento).",
        "6.5": "Permitir el adelantamiento.", "6.6": "Adelantar por la derecha.",
        "7.1": "Observación en intersección.", "7.2": "Señalización en intersección.",
        "7.3": "Posición en intersección.", "7.4": "Velocidad en intersección.",
        "7.5": "Detención en intersección.", "7.6": "Reanudación en intersección.",
        "8.1": "Observación/cambio de sentido.", "8.2": "Señalización en cambio de sentido.",
        "8.3": "Selección lugar cambio sentido.", "8.4": "Ejecución cambio sentido.",
        "9.1": "Observación parada/estacionamiento.", "9.2": "Señalización parada/estacionamiento.",
        "9.3": "Selección lugar parada/estacionamiento.", "9.4": "Ejecución parada/estacionamiento.",
        "11.1": "Obediencia agentes.", "11.2": "Obediencia balizamientos.",
        "11.3": "Obediencia semáforos.", "11.4": "Obediencia señales verticales.",
        "11.5.1": "Marcas blancas longitudinales.", "11.5.2": "Marcas blancas transversales.",
        "11.5.3": "Señales horizontales circulación.", "11.5.4": "Otras marcas blancas.",
        "11.5.5": "Marcas de otros colores.", "12.1": "Mandos de luces.",
        "12.2": "Posición de luces.", "12.3": "Luces de cruce.", "12.4": "Luces de carretera.",
        "12.5": "Antinieblas.", "12.6": "Luces de emergencia.",
        "13.1.1": "Puesta en marcha.", "13.1.2": "Embrague.", "13.1.3": "Freno de servicio.",
        "13.1.4": "Acelerador.", "13.1.5": "Caja de velocidades.",
        "13.1.6": "Freno de estacionamiento.", "13.1.7": "Volante.",
        "13.1.8": "Conducción eficiente.", "13.2.1": "Embrague y freno combinados.",
        "13.2.2": "Embrague y acelerador combinados.", "13.2.3": "Embrague y caja de velocidades.",
        "13.2.4": "Embrague y dirección.", "13.2.5": "Freno y dirección.",
        "13.2.6": "Acelerador y caja de velocidades.", "14.1": "Limpia/lavaparabrisas.",
        "14.2": "Señales acústicas.", "14.3": "Accesorios de seguridad.",
        "14.4": "Accesorios de visibilidad.", "15.1.1": "Accidente.",
        "15.1.2": "Maniobra evasiva.", "15.1.3": "Falta de visibilidad.",
        "15.1.4": "Pérdida de dominio.", "15.1.5": "Caída motocicleta.",
        "15.1.6": "Intervención del profesor.", "15.2": "Subirse al bordillo.",
        "15.3": "No seguir indicaciones del examinador."
    }

    def __init__(self, numero_whatsapp, dni, fecha_examen, fecha_nacimiento, permiso):
        self.numero_whatsapp = numero_whatsapp
        self.dni = dni
        self.fecha_examen = fecha_examen
        self.fecha_nacimiento = fecha_nacimiento
        self.permiso = permiso
        logger.info(f"Inicializando bot para DNI: {dni}, Permiso: {permiso}")
        os.makedirs(PROFILE_DIR, exist_ok=True)
        self._setup_driver()

    def _setup_driver(self):
        logger.info(f"Configurando driver Chrome para {self.dni}")
        opts = Options()
        opts.add_argument(f"--user-data-dir={PROFILE_DIR}")
        #opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
        logger.info(f"Driver Chrome configurado correctamente para {self.dni}")

    def cerrar(self):
        try:
            self.driver.quit()
            logger.info(f"Driver cerrado correctamente para {self.dni}")
        except Exception as e:
            logger.error(f"Error al cerrar navegador para {self.dni}: {e}")

    def consultar_nota(self):
        logger.info(f"Consultando nota DGT para {self.dni}")
        d = self.driver
        d.get("https://sedeclave.dgt.gob.es/WEB_NOTP_CONSULTA/consultaNota.faces")
        WebDriverWait(d,15).until(EC.presence_of_element_located((By.NAME,"formularioBusquedaNotas:nifnie")))
        
        logger.info(f"Rellenando formulario DGT para {self.dni}")
        d.find_element(By.NAME,"formularioBusquedaNotas:nifnie").send_keys(self.dni)
        d.find_element(By.NAME,"formularioBusquedaNotas:fechaExamen").send_keys(self.fecha_examen)
        d.find_element(By.NAME,"formularioBusquedaNotas:clasepermiso").send_keys(self.permiso)
        d.find_element(By.NAME,"formularioBusquedaNotas:fechaNacimiento").send_keys(self.fecha_nacimiento)
        d.find_element(By.NAME,"formularioBusquedaNotas:j_id51").click()
        
        WebDriverWait(d,15).until(lambda w: w.execute_script("return document.readyState")=="complete")
        html = d.page_source
        soup = BeautifulSoup(html, "html.parser")
        
        if "No hay ningún registro" in html:
            logger.info(f"No hay nota disponible aún para {self.dni}")
            winsound.Beep(1000,500)
            self.mensaje = "🔴 Aún no hay nota."
            return False

        logger.info(f"¡Nota encontrada para {self.dni}!")
        cal = soup.select_one("#formularioResultadoNotas\\:j_id38\\:0\\:j_id70")
        cal_text = cal.get_text(strip=True) if cal else "DESCONOCIDO"
        logger.info(f"Calificación para {self.dni}: {cal_text}")
        
        tabla = soup.find("table", {"id": lambda x: x and "tablaRegistros" in x})
        claves = {"Eliminatorias":[], "Deficientes":[], "Leves":[]}
        if tabla:
            fila = tabla.find("tr", class_= ["resultadoImpar","resultadoPar"])
            datos = [td.get_text(strip=True) for td in fila.find_all("td")]
            for cat, val in zip(claves.keys(), datos):
                claves[cat] = [i.strip() for i in val.split("-") if i.strip() and i.strip()!="0"]

        # Log de las claves encontradas
        for cat, items in claves.items():
            if items:
                logger.info(f"{self.dni} - {cat}: {items}")

        msg = f"📋 Calificación: {cal_text}\n\n"
        for cat, items in claves.items():
            msg += f"{cat.upper()} ({len(items)}):\n"
            if items:
                for clave in items:
                    desc = self.CLAVES_DGT.get(clave, "Descripción no disponible")
                    msg += f"  ➔ {clave}: {desc}\n"
            else:
                msg += "  - Ninguna\n"
            msg += "\n"

        if cal_text.upper() == "APTO":
            msg += "🟢 APTO. Recoge la L e imprime autorización provisional.\n\n"
        else:
            msg += "🔴 NO APTO aún.\n\n"
        self.mensaje = msg.strip()
        return True

    def intro(self):
        logger.info(f"Reproduciendo sonido de notificación para {self.dni}")
        winsound.Beep(440,200); winsound.Beep(494,200); winsound.Beep(523,200)

    def enviar_whatsapp(self):
        logger.info(f"Enviando WhatsApp a {self.numero_whatsapp} para {self.dni}")
        d = self.driver
        num = self.numero_whatsapp.replace("+","").replace(" ","")
        encoded = requests.utils.quote(self.mensaje)
        whatsapp_url = f"https://web.whatsapp.com/send?phone={num}&text={encoded}&app_absent=0"
        
        logger.info(f"Navegando a WhatsApp Web para {self.dni}")
        d.get(whatsapp_url)
        
        try:
            WebDriverWait(d, 30).until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[contenteditable='true']")))
            logger.info(f"WhatsApp Web cargado para {self.dni}")
            sleep(5)
            
            for intento in range(5):
                try:
                    d.execute_script('document.querySelectorAll("#main > footer button")[2].click();')
                    logger.info(f"Intento {intento+1} de envío para {self.dni}")
                    sleep(1)
                except Exception as e:
                    logger.warning(f"Error en intento {intento+1} para {self.dni}: {e}")
            
            logger.info(f"📤 Mensaje enviado correctamente a {self.numero_whatsapp} para {self.dni}")
            return True
        except Exception as ex:
            logger.error(f"Error al enviar WhatsApp para {self.dni}: {ex}")
            return False

if __name__=="__main__":
    logger.info("Iniciando servidor DGT API en puerto 5000 (HTTP)")
    logger.info("=== CONFIGURACIÓN DEL SERVIDOR ===")
    logger.info("Puerto: 5000")
    logger.info("Protocolo: HTTP (forzado)")
    logger.info("Host: 0.0.0.0 (todas las interfaces)")
    logger.info("===================================")
    
    # Forzar puerto 5000 y HTTP
    try:
        app.run(host="0.0.0.0", port=5000, info=False, ssl_context=None, threaded=True)
    except Exception as e:
        logger.error(f"Error al iniciar servidor: {e}")
        logger.info("Intentando reiniciar en puerto 5000...")
        app.run(host="0.0.0.0", port=5000)
