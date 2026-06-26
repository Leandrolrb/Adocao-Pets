from django.urls import path
from . import views

app_name = 'adoptions'

urlpatterns = [
    path('solicitar/<int:pet_id>/', views.request_adoption, name='request'),
    path('meus-pedidos/', views.donor_dashboard, name='dashboard'),
    path('minhas-solicitacoes/', views.adopter_dashboard, name='adopter_dashboard'),
    path('responder/<int:request_id>/', views.respond_request, name='respond'),
]