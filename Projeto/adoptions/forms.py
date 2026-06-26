from django import forms
from .models import AdoptionRequest

class AdoptionRequestForm(forms.ModelForm):
    class Meta:
        model = AdoptionRequest
        fields = ['adopter_message']
        widgets = {
            'adopter_message': forms.Textarea(attrs={
                'class': 'form-control rounded-3', 
                'rows': 5, 
                'placeholder': 'Descreva sua rotina, se tem outros animais, se mora em casa/apartamento e por que adoraria ter este pet.'
            })
        }
