from django.db import models

# Create your models here.
class Empresa(models.Model):
    #o cmapo id é criado automaticamente
    nome = models.TextField()
    telefone = models.TextField(null=True, blank=True)