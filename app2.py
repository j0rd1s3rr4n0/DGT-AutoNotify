
from flask import Flask, request, jsonify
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

# Configurar logging
logging.basicConfig(filename='logs.txt', level=logging.INFO, format='%(asctime)s - %(message)s')

app = Flask(__name__)
PROFILE_DIR = os.path.abspath("chrome_profile")

@app.route('/status')
def status():
    return jsonify({"status": "online", "message": "API DGT lista"})

@app.route('/enviar', methods=['POST'])
def enviar():
    try:
        logging.info(f"Headers: {dict(request.headers)}")
        logging.info(f"Raw data: {request.data}")
        data = request.get_json(force=True, silent=False)
        logging.info(f"JSON received: {data}")
    except Exception as e:
        logging.error(f"Error leyendo JSON: {e}")
        return jsonify({"resultado": "ERROR", "mensaje": "JSON inválido"}), 400

    required = ['numero', 'dni', 'fecha_examen', 'fecha_nacimiento', 'permiso']
    if not all(k in data for k in required):
        logging.warning("Faltan parámetros en la petición")
        return jsonify({"rzºesultado": "ERROR", "mensaje": "Faltan parámetros"}), 400

    result = {}

    def background_task():
        bot = None
        try:
            bot = DGTWhatsAppBot(
                numero_whatsapp=data['numero'],
                dni=data['dni'],
                fecha_examen=data['fecha_examen'],
                fecha_nacimiento=data['fecha_nacimiento'],
                permiso=data['permiso']
            )
            success = bot.consultar_nota()
            bot.intro()
            if success:
                sent = bot.enviar_whatsapp()
                result['resultado'] = "APTO" if sent else "ERROR_WHATS"
            else:
                result['resultado'] = "NO_APTO"
            result['mensaje'] = bot.mensaje
            logging.info(f"Resultado: {result}")
        except Exception as e:
            result['resultado'] = "ERROR"
            result['mensaje'] = str(e)
            logging.error(f"Error en background_task: {e}")
        finally:
            if bot:
                bot.cerrar()

    t = threading.Thread(target=background_task, daemon=True)
    t.start()
    t.join(timeout=300)

    if not result:
        logging.warning("Proceso excedido o en segundo plano")
        return jsonify({"resultado": "EN_PROCESO", "mensaje": "Tiempo excedido o proceso en segundo plano"}), 202

    return jsonify(result), 200

# Resto de la clase DGTWhatsAppBot queda igual

if __name__ == "__main__":
    # Forzar ejecución en 0.0.0.0:5000 en HTTP
    app.run(host="0.0.0.0", port=5000)
