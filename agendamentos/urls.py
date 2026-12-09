from django.urls import path
from . import views

urlpatterns = [
    path('agendar-visita/<int:animal_id>/', views.agendar_visita, name='agendar_visita'),
    path('mensagens/', views.mensagens, name='mensagens'),
    path('agendamentos/', views.agendamentos, name='agendamentos'),
    path('notificacoes/', views.notificacoes, name='notificacoes'),
    path('agend_completo/<int:agendamento_id>/', views.agend_completo, name='agend_completo'),
]
