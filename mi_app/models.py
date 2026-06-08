from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre

class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    
    # RELACIÓN UNO A MUCHOS: Un autor tiene muchos libros (ForeignKey)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    
    # RELACIÓN MUCHOS A MUCHOS: Un libro tiene varias categorías (ManyToManyField)
    categorias = models.ManyToManyField(Categoria)

    def __str__(self):
        return self.titulo