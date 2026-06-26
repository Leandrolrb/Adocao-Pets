from django.shortcuts import render
from pets.models import Pet

def home(request):
    # Pega apenas pets que estão "Disponíveis" e traz os 6 mais recentes adicionados
    available_pets = Pet.objects.filter(status=Pet.Status.AVAILABLE).order_by('-created_at')[:6]
    return render(request, 'home.html', {'pets': available_pets})
