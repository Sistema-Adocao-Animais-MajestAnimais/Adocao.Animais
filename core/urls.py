from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='login'),
    path('pagina-principal/', views.pagina_principal, name='pagina_principal'),
]
