from django.db import models

# Create your models here.
class TuModelo(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()