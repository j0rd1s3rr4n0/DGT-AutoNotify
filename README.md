# 🚗 DGT WhatsApp Bot - Consulta Automática de Notas de Examen

## ⚠️ Aviso importante

[![DGT Logo](assets/banner.png)](https://www.dgt.es)

**Esta aplicación no está afiliada, asociada ni respaldada por la Dirección General de Tráfico (DGT).**  
Es una herramienta **no oficial** creada de forma independiente con fines educativos y prácticos.  
Toda la información se obtiene desde la página pública de la DGT mediante automatización de consultas.  

> El uso de este programa es responsabilidad del usuario. No debe usarse con fines maliciosos ni para obtener información de terceros sin consentimiento.

## 📖 ¿Qué es este programa?

¡Hola! 👋 Este programa te ayuda a recibir automáticamente tu nota del examen de conducir de la DGT por WhatsApp. Es como tener un asistente personal que revisa constantemente si ya han publicado tu nota.

## 🤔 ¿Qué hace exactamente este programa?

Imagínate que tienes que entrar cada 5 minutos a la página de la DGT para ver si ya salió tu nota del examen. Este programa hace eso por ti automáticamente y cuando encuentra tu nota, te la envía por WhatsApp con todos los detalles.

## 📋 ¿Qué necesitas antes de empezar?

🔒 Aviso sobre tratamiento de datos personales

Para facilitar el envío automático de tu nota del examen por WhatsApp, el archivo PDF será subido temporalmente a un servidor seguro.

Este archivo:
	•	🔐 Se aloja en una ruta aleatoria de un solo uso
	•	🧹 Se elimina automáticamente tras el primer acceso o envío
	•	🚫 No es indexado, visible públicamente ni compartido con terceros
	•	🗑️ No se guarda ninguna copia ni historial

Al continuar, declaras que:
	•	Eres el titular legítimo de los datos introducidos
	•	Aceptas este tratamiento temporal exclusivamente para este fin

📌 Esta herramienta es totalmente independiente de la Dirección General de Tráfico (DGT) y se ofrece con fines personales, educativos y no comerciales.

🧠 Además, el código es de código abierto (open source).
Si prefieres no enviar el archivo a nuestro servidor, puedes modificar el código fácilmente para usar tu propio servidor o desactivar esta función.

### 1. Descargar Google Chrome 🌐
- Si no lo tienes, descárgalo de [https://chrome.google.com/](https://chrome.google.com/)
- Asegúrate de que esté actualizado
- **¡Es lo único que necesitas instalar!**

### 2. Tener WhatsApp Web funcionando 📱
- Abre WhatsApp en tu teléfono
- Ve a Configuración > Dispositivos vinculados
- Escanea el código QR de WhatsApp Web (el programa te ayudará con esto)

## � Instalación súper fácil

### Paso 1: Descargar el programa
1. Descarga el archivo `DGT-WhatsApp-Bot.exe` 
2. Ponlo en una carpeta (por ejemplo: `C:\DGT-Bot\`)
3. **¡Ya está!** No necesitas instalar Python ni librerías

### Paso 2: Ejecutar por primera vez
1. Haz doble clic en `DGT-WhatsApp-Bot.exe`
2. Se abrirá una ventanita con formularios
3. **Si Windows te pregunta sobre seguridad**, haz clic en "Más información" y luego "Ejecutar de todas formas"

## 📱 Primera vez: Configurar WhatsApp

**La primera vez que ejecutes el programa:**

1. Se abrirá Google Chrome automáticamente
2. Irá a WhatsApp Web
3. **IMPORTANTE**: Escanea el código QR con tu teléfono
4. Una vez que veas tus chats en la pantalla, vuelve a la ventana del programa
5. Presiona ENTER en la consola negra que aparece
6. El programa guardará tu sesión (no tendrás que escanear de nuevo)

## 🖥️ Cómo usar la aplicación

### Llenar el formulario:

1. **Número WhatsApp**: 
   - Escribe tu número completo con código de país
   - Ejemplo: `+34612345678` (España)
   - Ejemplo: `+54911234567` (Argentina)

2. **DNI**: 
   - Escribe tu DNI completo con la letra
   - Ejemplo: `12345678Z`
   - También funciona con NIE: `X1234567L`

3. **Fecha Examen**: 
   - Selecciona el día que hiciste el examen
   - Formato: DD/MM/AAAA

4. **Fecha Nacimiento**: 
   - Tu fecha de nacimiento
   - Formato: DD/MM/AAAA

5. **Permiso**: 
   - Selecciona el tipo de permiso que examinaste
   - Ejemplos: B (coche), A2 (moto), etc.

### Ejecutar:
1. Haz clic en **"Enviar por WhatsApp"**
2. El programa empezará a revisar cada 5 minutos
3. Cuando encuentre tu nota, te llegará un WhatsApp automáticamente
4. **¡Puedes minimizar la ventana y hacer otras cosas!**

## 📨 ¿Qué recibirás por WhatsApp?

Cuando salga tu nota, recibirás un mensaje como este:

```
📋 Calificación: APTO

ELIMINATORIAS (0):
  - Ninguna

DEFICIENTES (1):
  ➔ 4.2: Separación frontal.

LEVES (2):
  ➔ 7.1: Observación en intersección.
  ➔ 12.3: Luces de cruce.

🟢 Has sido calificado como APTO. Pásate por tu autoescuela a recoger la L y recuerda imprimir la autorización provisional.

🔗 Descarga tu autorización provisional aquí:
https://ejemplo.com/tu-pdf
```

## ⚠️ Problemas comunes y soluciones

### "Windows Defender bloquea el programa"
- Es normal, el programa es nuevo y Windows no lo reconoce
- Haz clic en "Más información" y luego "Ejecutar de todas formas"
- O añade el .exe a las excepciones de Windows Defender

### "No se abre Chrome" o "ChromeDriver no encontrado"
- Asegúrate de tener Google Chrome instalado
- Cierra Chrome completamente antes de ejecutar el programa
- El programa descarga automáticamente el driver necesario

### "Error de WhatsApp"
- Cierra Chrome completamente
- Borra la carpeta `chrome_profile` (se crea donde está el .exe)
- Ejecuta el programa de nuevo y escanea el QR otra vez

### "No funciona el número de WhatsApp"
- Asegúrate de poner el código de país (+34 para España)
- El número debe existir y tener WhatsApp
- Ejemplo correcto: `+34612345678`

### El programa se cierra solo
- Revisa que todos los datos estén correctos
- Mira si hay errores en la consola negra
- Asegúrate de que la fecha del examen no sea futura

### "El programa es muy lento al iniciar"
- Es normal la primera vez, está descargando componentes
- Las siguientes veces será más rápido

## 🚨 ¿Qué hacer si algo no funciona?

1. **Cierra todo** (Chrome, el programa, etc.)
2. **Borra** la carpeta `chrome_profile` (está donde pusiste el .exe)
3. **Ejecuta** `DGT-WhatsApp-Bot.exe` de nuevo
4. **Escanea** el QR de WhatsApp otra vez
5. Si sigue sin funcionar, revisa que:
   - Todos los datos estén bien escritos
   - Tengas internet
   - Chrome esté actualizado
   - No tengas antivirus bloqueando el programa

## 📞 Notas importantes

- ⏰ El programa revisa cada 5 minutos automáticamente con un máximo de 4 días
- 🔄 Se ejecuta hasta que encuentra tu nota
- 💾 Guarda el PDF de tu nota en la carpeta `descargas` (se crea automáticamente)
- 🔒 Tu sesión de WhatsApp queda guardada (no necesitas escanear cada vez)
- 🚫 No compartas tu carpeta `chrome_profile` con nadie
- 💻 Puedes minimizar la ventana y seguir usando tu ordenador
- 🔌 No apagues el ordenador mientras esperas tu nota

## 📁 ¿Qué archivos se crean?

El programa crea automáticamente estas carpetas donde está el .exe:
- `chrome_profile/` - Guarda tu sesión de WhatsApp
- `descargas/` - Aquí se guardan los PDFs de tus notas

## 🎉 ¡Y eso es todo!

Una vez configurado, el programa trabaja solo. Puedes dejarlo ejecutándose y hacer otras cosas mientras esperas tu nota. Solo necesitas Chrome instalado, ¡nada más!

---

**Desarrollado por [@j0rd1s3rr4n0](https://github.com/j0rd1s3rr4n0)**

¿Dudas? ¡Revisa este README de nuevo, todo está explicado paso a paso! 😊

## 🖥️ Cómo usar la aplicación

### Llenar el formulario:

1. **Número WhatsApp**: 
   - Escribe tu número completo con código de país
   - Ejemplo: `+34612345678` (España)
   - Ejemplo: `+54911234567` (Argentina)

2. **DNI**: 
   - Escribe tu DNI completo con la letra
   - Ejemplo: `12345678Z`
   - También funciona con NIE: `X1234567L`

3. **Fecha Examen**: 
   - Selecciona el día que hiciste el examen
   - Formato: DD/MM/AAAA

4. **Fecha Nacimiento**: 
   - Tu fecha de nacimiento
   - Formato: DD/MM/AAAA

5. **Permiso**: 
   - Selecciona el tipo de permiso que examinaste
   - Ejemplos: B (coche), A2 (moto), etc.

### Ejecutar:
1. Haz clic en **"Enviar por WhatsApp"**
2. El programa empezará a revisar cada 5 minutos
3. Cuando encuentre tu nota, te llegará un WhatsApp automáticamente

## 📨 ¿Qué recibirás por WhatsApp?

Cuando salga tu nota, recibirás un mensaje como este:

```
📋 Calificación: APTO

ELIMINATORIAS (0):
  - Ninguna

DEFICIENTES (1):
  ➔ 4.2: Separación frontal.

LEVES (2):
  ➔ 7.1: Observación en intersección.
  ➔ 12.3: Luces de cruce.

🟢 Has sido calificado como APTO. Pásate por tu autoescuela a recoger la L y recuerda imprimir la autorización provisional.

🔗 Descarga tu autorización provisional aquí:
https://ejemplo.com/tu-pdf
```

## ⚠️ Problemas comunes y soluciones

### "No se pudo importar selenium"
- Instala Python correctamente con "Add to PATH" marcado
- Ejecuta `pip install selenium` de nuevo

### "ChromeDriver no encontrado"
- El programa lo descarga automáticamente
- Asegúrate de tener internet

### "Error de WhatsApp"
- Cierra Chrome completamente
- Borra la carpeta `chrome_profile`
- Ejecuta el programa de nuevo y escanea el QR otra vez

### "No funciona el número de WhatsApp"
- Asegúrate de poner el código de país (+34 para España)
- El número debe existir y tener WhatsApp
- Ejemplo correcto: `+34612345678`

### El programa se cierra solo
- Revisa que todos los datos estén correctos
- Mira si hay errores en la consola negra
- Asegúrate de que la fecha del examen no sea futura

## 🔧 Configuración avanzada (opcional)

### Cambiar el tiempo de espera
En el archivo `dgtbot.py`, línea que dice `tt.sleep(300)`:
- 300 = 5 minutos
- 600 = 10 minutos
- 180 = 3 minutos

### Desactivar el sonido
En `onlyselenium.py`, comenta o borra las líneas que dicen `winsound.Beep`

## 🚨 ¿Qué hacer si algo no funciona?

1. **Cierra todo** (Chrome, el programa, etc.)
2. **Borra** la carpeta `chrome_profile`
3. **Ejecuta** `python dgtbot.py` de nuevo
4. **Escanea** el QR de WhatsApp otra vez
5. Si sigue sin funcionar, revisa que:
   - Todos los datos estén bien escritos
   - Tengas internet
   - Chrome esté actualizado

## 📞 Notas importantes

- ⏰ El programa revisa cada 5 minutos automáticamente
- 🔄 Se ejecuta hasta que encuentra tu nota
- 💾 Guarda el PDF de tu nota en la carpeta `descargas`
- 🔒 Tu sesión de WhatsApp queda guardada (no necesitas escanear cada vez)
- 🚫 No compartas tu perfil de Chrome con nadie

## 🎉 ¡Y eso es todo!

Una vez configurado, el programa trabaja solo. Puedes dejarlo ejecutándose y hacer otras cosas mientras esperas tu nota.

---

**Desarrollado por [@j0rd1s3rr4n0](https://github.com/j0rd1s3rr4n0)**

¿Dudas? ¡Revisa este README de nuevo, todo está explicado paso a paso! 😊
