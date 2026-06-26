import django_filters
from django import forms
from .models import Pet

class PetFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='Nome', widget=forms.TextInput(attrs={'class': 'form-control'}))
    breed = django_filters.CharFilter(lookup_expr='icontains', label='Raça', widget=forms.TextInput(attrs={'class': 'form-control'}))
    location = django_filters.CharFilter(lookup_expr='icontains', label='Localização', widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: São Paulo'}))
    
    class Meta:
        model = Pet
        fields = {
            'species': ['exact'],
            'size': ['exact'],
            'age_group': ['exact'],
            'is_castrated': ['exact'],
            'is_vaccinated': ['exact'],
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Apply CSS classes to generated choice fields
        for field in self.form.fields:
            if isinstance(self.form.fields[field], (forms.ChoiceField, forms.TypedChoiceField)):
                self.form.fields[field].widget.attrs.update({'class': 'form-select'})
            elif isinstance(self.form.fields[field], forms.BooleanField) or isinstance(self.form.fields[field], forms.NullBooleanField):
                self.form.fields[field].widget.attrs.update({'class': 'form-check-input'})
