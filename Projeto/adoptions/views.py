from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from pets.models import Pet
from .models import AdoptionRequest
from .forms import AdoptionRequestForm

@login_required
def request_adoption(request, pet_id):
    pet = get_object_or_404(Pet, pk=pet_id)
    
    # Validação de perfil (Apenas Adotantes podem enviar)
    if request.user.role != 'ADOTANTE':
        messages.error(request, "Apenas perfis de 'Interessado em Adotar' podem solicitar adoção.")
        return redirect('pets:detail', pk=pet.id)
        
    # Validação de solicitação duplicada
    existing_request = AdoptionRequest.objects.filter(pet=pet, adopter=request.user).exists()
    if existing_request:
        messages.warning(request, "Você já possui uma solicitação enviada para este pet. Aguarde o retorno do responsável.")
        return redirect('pets:detail', pk=pet.id)

    # Processamento do Formulário
    if request.method == 'POST':
        form = AdoptionRequestForm(request.POST)
        if form.is_valid():
            new_request = form.save(commit=False)
            new_request.pet = pet
            new_request.adopter = request.user
            new_request.save()
            
            # Muda o status do pet para "Em Processo"
            pet.status = Pet.Status.IN_PROGRESS
            pet.save()
            
            messages.success(request, f"Sua solicitação de adoção do(a) {pet.name} foi enviada com sucesso! O responsável entrará em contato.")
            return redirect('pets:detail', pk=pet.id)
    else:
        form = AdoptionRequestForm()
        
    return render(request, 'adoptions/request_adoption.html', {'form': form, 'pet': pet})

@login_required
def donor_dashboard(request):
    if request.user.role not in ['DOADOR', 'ADMIN']:
        messages.error(request, "Apenas ONGs e Doadores têm acesso ao painel de solicitações.")
        return redirect('core:home')
        
    # Busca todas as solicitações referentes aos pets DESTE doador em específico
    requests_received = AdoptionRequest.objects.filter(pet__owner=request.user).select_related('pet', 'adopter').order_by('-created_at')
    
    return render(request, 'adoptions/donor_dashboard.html', {'requests': requests_received})

@login_required
def respond_request(request, request_id):
    # Pega apenas solicitações cujos pets PERTENCEM a este usuário logado
    adoption_req = get_object_or_404(AdoptionRequest, pk=request_id, pet__owner=request.user)
    
    if request.method == 'POST':
        action = request.POST.get('action') # 'approve' ou 'reject'
        justification = request.POST.get('donor_justification', '')
        
        adoption_req.donor_justification = justification
        
        if action == 'approve':
            adoption_req.status = AdoptionRequest.Status.APPROVED
            # Se for aprovado, o pet definitivamente é Adotado e sai da vitrine
            adoption_req.pet.status = Pet.Status.ADOPTED
            adoption_req.pet.save()
            
            # Rejeita automaticamente todas as outras solicitações pendentes para o mesmo Pet
            other_requests = AdoptionRequest.objects.filter(pet=adoption_req.pet, status=AdoptionRequest.Status.PENDING).exclude(id=adoption_req.id)
            other_requests.update(
                status=AdoptionRequest.Status.REJECTED, 
                donor_justification='Este pet já foi adotado por outra família. Que tal buscar um novo amigo em nossa plataforma?'
            )
            
            messages.success(request, f"Eba! A adoção de {adoption_req.pet.name} foi Confirmada!")
            
        elif action == 'reject':
            adoption_req.status = AdoptionRequest.Status.REJECTED
            # Se foi rejeitada, o Pet pode voltar a ficar disponível se não tiver outras pendentes (lógica simplificada)
            adoption_req.pet.status = Pet.Status.AVAILABLE
            adoption_req.pet.save()
            messages.info(request, f"Você rejeitou a solicitação de {adoption_req.adopter.first_name}.")
            
        adoption_req.save()
        
    return redirect('adoptions:dashboard')

@login_required
def adopter_dashboard(request):
    if request.user.role != 'ADOTANTE':
        messages.error(request, "Apenas perfis de 'Interessado em Adotar' têm acesso ao painel de acompanhamento.")
        return redirect('core:home')
        
    # Busca todas as solicitações feitas por ESTE usuário
    my_requests = AdoptionRequest.objects.filter(adopter=request.user).select_related('pet', 'pet__owner').order_by('-updated_at')
    
    return render(request, 'adoptions/adopter_dashboard.html', {'requests': my_requests})

