from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm

styles = getSampleStyleSheet()

doc = SimpleDocTemplate(
    "reportes/Reporte_Automatizacion.pdf"
)

elementos = []

titulo = Paragraph(
    "<b>REPORTE DE EJECUCIÓN DE AUTOMATIZACIÓN</b>",
    styles["Title"]
)

elementos.append(titulo)
elementos.append(Spacer(1, 0.7 * cm))

datos = [

    ["Código", "Script", "Resultado"],

    ["SA-01", "Login", "PASS"],

    ["SA-02", "CRUD Estudiantes", "PASS"],

    ["SA-03", "Registro de Textos", "PASS"],

    ["SA-04", "Generación de Audio", "PASS"],

    ["SA-05", "Generación de Braille", "PASS"],

    ["SA-06", "Backups", "PASS"]

]

tabla = Table(datos)

tabla.setStyle(

    TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

        ("ALIGN", (0, 0), (-1, -1), "CENTER"),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        ("BOTTOMPADDING", (0, 0), (-1, 0), 10)

    ])

)

elementos.append(tabla)

elementos.append(Spacer(1, 1 * cm))

elementos.append(

    Paragraph("<b>Total de pruebas:</b> 6", styles["Normal"])

)

elementos.append(

    Paragraph("<b>Pruebas exitosas:</b> 6", styles["Normal"])

)

elementos.append(

    Paragraph("<b>Pruebas fallidas:</b> 0", styles["Normal"])

)

elementos.append(

    Paragraph("<b>Porcentaje de éxito:</b> 100%", styles["Normal"])

)

elementos.append(Spacer(1, 1 * cm))

elementos.append(

    Paragraph(

        "Sistema Educativo APRECIA<br/>"

        "Automatización realizada con Selenium WebDriver y Python.",

        styles["Normal"]

    )

)

doc.build(elementos)

print("✅ Reporte PDF generado correctamente.")