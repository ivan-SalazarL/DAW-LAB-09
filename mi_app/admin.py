from django.contrib import admin
from .models import Autor, Categoria, Libro

# Registramos las tablas para poder verlas
admin.site.register(Autor)
admin.site.register(Categoria)
admin.site.register(Libro)