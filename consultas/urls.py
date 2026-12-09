from django.urls import path
from . import views

urlpatterns = [
    path('pesquisa/pets/', views.pesquisa_pets, name='pesquisa_pets'),
    path('pesquisa/instituicoes/', views.pesquisa_instituicoes, name='pesquisa_instituicoes'),
    path('animal/<int:animal_id>/', views.perfil_animal, name='perfil_animal'),
    path('perfil_ong/<int:ong_id>/', views.perfil_ong, name='perfil_ong'),
]
