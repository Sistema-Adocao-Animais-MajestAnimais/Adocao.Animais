from django.urls import path
from . import views

urlpatterns = [
    path('cadastro/usuario/', views.cadastro_usuario, name='cadastro_usuario'),
    path('cadastro/instituicao/', views.cadastro_instituicao, name='cadastro_instituicao'),
    path('perfil_usuario/', views.perfil_usuario, name='perfil_usuario'),
    path('logout/', views.logout_usuario, name='logout'),
]
