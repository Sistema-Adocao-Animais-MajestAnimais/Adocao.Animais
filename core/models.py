from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class Usuario(AbstractUser): # Herda funcionalidades que o sistema Django oferece
    nome = models.CharField(max_length=150)
    cpf = models.CharField(max_length=14, unique=True)
    email = models.EmailField(unique=True)

    REQUIRED_FIELDS = ['email', 'nome', 'cpf'] # Campos adicionais o Django para super

    def __str__(self):
        return self.nome