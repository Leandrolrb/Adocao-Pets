from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrador'
        DOADOR = 'DOADOR', 'Doador/ONG'
        ADOTANTE = 'ADOTANTE', 'Interessado em Adotar'

    role = models.CharField('Perfil', max_length=20, choices=Role.choices, default=Role.ADOTANTE)
    phone = models.CharField('Telefone', max_length=20, blank=True, null=True)
    cpf_cnpj = models.CharField('CPF/CNPJ', max_length=20, blank=True, null=True)
    address = models.TextField('Endereço', blank=True, null=True)

    def __str__(self):
        return f"{self.username} - {self.get_role_display()}"
