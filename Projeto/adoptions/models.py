from django.db import models
from django.conf import settings
from pets.models import Pet

class AdoptionRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pendente'
        APPROVED = 'APPROVED', 'Aprovada'
        REJECTED = 'REJECTED', 'Rejeitada'

    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='adoption_requests', verbose_name='Pet')
    adopter = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='my_requests', 
        verbose_name='Interessado'
    )
    status = models.CharField('Status da Solicitação', max_length=20, choices=Status.choices, default=Status.PENDING)
    
    adopter_message = models.TextField(
        'Mensagem do Interessado', 
        help_text='Conte-nos por que você deseja adotar este pet e como será o ambiente para ele.'
    )
    
    donor_justification = models.TextField(
        'Justificativa / Retorno do Doador', 
        blank=True, 
        null=True, 
        help_text='Motivo pelo qual a solicitação foi aprovada ou rejeitada. Também pode ser usado para dar um retorno ao interessado.'
    )
    
    created_at = models.DateTimeField('Data da Solicitação', auto_now_add=True)
    updated_at = models.DateTimeField('Última Atualização', auto_now=True)

    class Meta:
        verbose_name = 'Solicitação de Adoção'
        verbose_name_plural = 'Solicitações de Adoção'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.adopter.username} quer adotar {self.pet.name} [{self.get_status_display()}]"
