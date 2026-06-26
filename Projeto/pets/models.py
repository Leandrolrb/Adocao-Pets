from django.db import models
from django.conf import settings

class Pet(models.Model):
    class Species(models.TextChoices):
        DOG = 'DOG', 'Cachorro'
        CAT = 'CAT', 'Gato'
        OTHER = 'OTHER', 'Outro'

    class Size(models.TextChoices):
        SMALL = 'SMALL', 'Pequeno'
        MEDIUM = 'MEDIUM', 'Médio'
        LARGE = 'LARGE', 'Grande'

    class AgeGroup(models.TextChoices):
        PUPPY = 'PUPPY', 'Filhote'
        ADULT = 'ADULT', 'Adulto'
        SENIOR = 'SENIOR', 'Idoso'

    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Disponível'
        IN_PROGRESS = 'IN_PROGRESS', 'Em Processo'
        ADOPTED = 'ADOPTED', 'Adotado'

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pets', verbose_name='Doador/ONG')
    name = models.CharField('Nome', max_length=100)
    species = models.CharField('Espécie', max_length=15, choices=Species.choices)
    breed = models.CharField('Raça', max_length=100, blank=True, null=True, help_text='Ex: Sem Raça Definida (SRD)')
    age_group = models.CharField('Faixa Etária', max_length=10, choices=AgeGroup.choices)
    age_exact = models.CharField('Idade (ex: 3 meses)', max_length=50, blank=True, null=True)
    size = models.CharField('Tamanho', max_length=10, choices=Size.choices)
    
    behavior = models.TextField('Comportamento', help_text='Descreva o temperamento do animal.')
    special_needs = models.TextField('Cuidados Especiais', blank=True, null=True, help_text='Informações sobre deficiências ou doenças crônicas.')
    
    is_castrated = models.BooleanField('Castrado(a)?', default=False)
    is_vaccinated = models.BooleanField('Vacinado(a)?', default=False)
    
    photo = models.ImageField('Foto do Pet', upload_to='pets/', blank=True, null=True)
    status = models.CharField('Status da Adoção', max_length=15, choices=Status.choices, default=Status.AVAILABLE)
    location = models.CharField('Localização (Cidade/Estado)', max_length=200, blank=True, null=True)
    
    created_at = models.DateTimeField('Adicionado em', auto_now_add=True)
    updated_at = models.DateTimeField('Última atualização', auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.get_species_display()})"


class MedicalRecord(models.Model):
    class RecordType(models.TextChoices):
        VACCINE = 'VACCINE', 'Vacina'
        PROCEDURE = 'PROCEDURE', 'Procedimento Médico/Cirúrgico'
        ALLERGY = 'ALLERGY', 'Alergia'
        OTHER = 'OTHER', 'Outro'

    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='medical_records', verbose_name='Pet')
    record_type = models.CharField('Tipo de Registro', max_length=15, choices=RecordType.choices)
    date = models.DateField('Data do Evento', blank=True, null=True)
    description = models.TextField('Descrição', help_text='Detalhes da vacina, remédio ou procedimento.')
    veterinarian = models.CharField('Veterinário/Clínica', max_length=150, blank=True, null=True)

    def __str__(self):
        return f"{self.get_record_type_display()} - {self.pet.name}"
