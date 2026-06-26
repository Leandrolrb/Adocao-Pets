from django.contrib import admin
from .models import AdoptionRequest

@admin.register(AdoptionRequest)
class AdoptionRequestAdmin(admin.ModelAdmin):
    list_display = ('pet', 'adopter', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('pet__name', 'adopter__username', 'adopter__email')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Informações Principais', {
            'fields': ('pet', 'adopter', 'status')
        }),
        ('Comunicações', {
            'fields': ('adopter_message', 'donor_justification')
        }),
        ('Datas', {
            'fields': ('created_at', 'updated_at')
        })
    )
