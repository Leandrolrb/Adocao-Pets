from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Pet
from .filters import PetFilter
from .forms import PetForm

@login_required
def pet_create(request):
    # Apenas Doadores/ONGs e Admins podem cadastrar pets
    if request.user.role not in ['DOADOR', 'ADMIN']:
        messages.error(request, "Apenas Doadores ou ONGs podem cadastrar novos pets.")
        return redirect('core:home')

    if request.method == 'POST':
        # request.FILES é obrigatório para salvar a imagem
        form = PetForm(request.POST, request.FILES)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            # Status já é AVAILABLE por padrão no models.py
            pet.save()
            messages.success(request, f"O pet {pet.name} foi cadastrado com sucesso! Ele já está disponível para adoção.")
            return redirect('pets:detail', pk=pet.pk)
    else:
        form = PetForm()

    return render(request, 'pets/pet_form.html', {'form': form})

def pet_list(request):
    # Base queryset for available pets only
    queryset = Pet.objects.filter(status=Pet.Status.AVAILABLE).order_by('-created_at')
    
    # Initialize our filter with query GET params
    pet_filter = PetFilter(request.GET, queryset=queryset)
    
    context = {
        'filter': pet_filter,
        'pets': pet_filter.qs,
    }
    return render(request, 'pets/pet_list.html', context)

def pet_detail(request, pk):
    # Fetch a pet's detail info (along with related Medical Records via template)
    pet = get_object_or_404(Pet, pk=pk)
    return render(request, 'pets/pet_detail.html', {'pet': pet})
