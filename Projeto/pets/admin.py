from django.contrib import admin
from .models import Pet, MedicalRecord

class MedicalRecordInline(admin.TabularInline):
    model = MedicalRecord
    extra = 1

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'age_group', 'size', 'status', 'owner')
    list_filter = ('status', 'species', 'age_group', 'size', 'is_castrated', 'is_vaccinated')
    search_fields = ('name', 'breed', 'location')
    inlines = [MedicalRecordInline]

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('record_type', 'pet', 'date', 'veterinarian')
    list_filter = ('record_type', 'date')
    search_fields = ('pet__name', 'description')
