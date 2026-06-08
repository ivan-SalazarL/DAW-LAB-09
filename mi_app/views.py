# --- Asegúrate de tener estas líneas en la parte de arriba ---
from django.core.mail import send_mail
from django.http import HttpResponse
from reportlab.pdfgen import canvas

# --- Tu vista del PDF ---
def reporte_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="reporte_lab09.pdf"'
    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 800, "Reporte del Laboratorio 9")
    p.setFont("Helvetica", 12)
    p.drawString(100, 770, "Este es un PDF generado desde Django usando ReportLab.")
    p.drawString(100, 750, "¡Relaciones de base de datos y PDFs completados!")
    p.showPage()
    p.save()
    return response

# --- Tu vista del Correo ---
def enviar_correo(request):
    # HTML y CSS de la tarjeta limpia con dos botones estilo moderno
    html_tarjeta_botones = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Laboratorio 9 - Éxito</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #f1f5f9;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .tarjeta {
                background-color: white;
                padding: 40px;
                border-radius: 16px;
                box-shadow: 0 10px 25px rgba(0,0,0,0.08);
                text-align: center;
                max-width: 420px;
                width: 90%;
                border-top: 5px solid #10b981;
            }
            .icono {
                font-size: 50px;
                margin-bottom: 15px;
            }
            h1 {
                color: #1e293b;
                font-size: 24px;
                margin-bottom: 10px;
            }
            p {
                color: #64748b;
                font-size: 16px;
                margin-bottom: 30px;
                line-height: 1.5;
            }
            /* Contenedor para alinear los botones uno al lado del otro */
            .flex-botones {
                display: flex;
                gap: 12px;
                justify-content: center;
            }
            .btn {
                flex: 1;
                padding: 12px 16px;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
                font-size: 14px;
                transition: all 0.2s;
                white-space: nowrap;
            }
            .btn-pdf {
                background-color: #0284c7;
                color: white;
            }
            .btn-pdf:hover {
                background-color: #0369a1;
            }
            .btn-admin {
                background-color: #f8fafc;
                color: #334155;
                border: 1px solid #cbd5e1;
            }
            .btn-admin:hover {
                background-color: #f1f5f9;
                border-color: #94a3b8;
            }
        </style>
    </head>
    <body>
        <div class="tarjeta">
            <div class="icono">✅</div>
            <h1>¡Correo Enviado!</h1>
            <p>El correo se envio correctamente.</p>
            
            <div class="flex-botones">
                <a href="/imprimir-pdf/" class="btn btn-pdf">📥 Descargar PDF</a>
                <a href="/admin/" class="btn btn-admin">⚙️ Ir al Admin</a>
            </div>
        </div>
    </body>
    </html>
    """

    try:
        send_mail(
            'Prueba de Laboratorio 9', 
            '¡Hola! Este es un correo enviado desde mi proyecto Django en Fedora.', 
            'tu_correo@gmail.com', # Tu correo de Gmail configurado
            ['correo_destino@gmail.com'], # El destino
            fail_silently=False,
        )
        return HttpResponse(html_tarjeta_botones)
    except Exception as e:
        return HttpResponse(f"Hubo un error al enviar el correo: {e}")