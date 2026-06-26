from django.urls import path
from . import views

app_name = 'pets'

urlpatterns = [
    path('buscar/', views.pet_list, name='list'),
    path('cadastrar/', views.pet_create, name='create'),
    path('<int:pk>/', views.pet_detail, name='detail'),
]
