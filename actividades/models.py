from django.db import models

class Actividad(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Esta línea es para que en el Admin se muestre el título y no "Actividad object (1)"
        return self.titulo