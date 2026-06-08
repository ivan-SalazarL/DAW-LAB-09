from django.contrib import admin
from django.urls import path
from mi_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('imprimir-pdf/', views.reporte_pdf, name='reporte_pdf'),
    # Agregamos la ruta para enviar el correo
    path('enviar-correo/', views.enviar_correo, name='enviar_correo'),
]