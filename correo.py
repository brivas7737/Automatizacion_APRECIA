import smtplib
from email.message import EmailMessage
from pathlib import Path

EMAIL = "brianrivasnava@gmail.com"
PASSWORD = "gblu yabo lzfj uird"

DESTINO = "lpze.briansebastian.rivas.na@unifranz.edu.bo"

mensaje = EmailMessage()

mensaje["Subject"] = "Reporte de Automatización - Sistema Educativo APRECIA"
mensaje["From"] = EMAIL
mensaje["To"] = DESTINO

mensaje.set_content(
"""
Estimado usuario:

Se adjunta el reporte generado automáticamente por el Sistema Educativo APRECIA.

Resultados obtenidos:

✓ SA-01 Login
✓ SA-02 CRUD Estudiantes
✓ SA-03 Registro de Textos
✓ SA-04 Generación de Audio
✓ SA-05 Generación de Braille
✓ SA-06 Backup

Total de pruebas: 6
Pruebas exitosas: 6
Pruebas fallidas: 0
Porcentaje de éxito: 100%

Saludos cordiales.

Sistema Educativo APRECIA
Automatización con Selenium y Python.
"""
)

archivo = Path("reportes/Reporte_Automatizacion.pdf")

with open(archivo, "rb") as f:
    mensaje.add_attachment(
        f.read(),
        maintype="application",
        subtype="pdf",
        filename=archivo.name
    )

try:

    servidor = smtplib.SMTP("smtp.gmail.com", 587)
    servidor.starttls()

    servidor.login(EMAIL, PASSWORD)

    servidor.send_message(mensaje)

    servidor.quit()

    print("✅ Correo enviado correctamente.")

except Exception as e:

    print("❌ Error al enviar el correo:")
    print(e)