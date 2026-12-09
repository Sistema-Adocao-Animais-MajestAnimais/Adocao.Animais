
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth import get_user_model
from core.forms import LoginForm
from consultas.models import Animal


def login(request):
    form = LoginForm(
        request.POST if request.method == 'POST' else None
    )

    if request.method == 'POST':
        if form.is_valid():
            email = form.cleaned_data['email']
            senha = form.cleaned_data['senha']

            Usuario = get_user_model()

            try:
                usuario = Usuario.objects.get(email=email)

                usuario_autenticado = authenticate(
                    request,
                    username=usuario.username,
                    password=senha
                )

                if usuario_autenticado is not None:
                    auth_login(request, usuario_autenticado)

                    resposta = redirect('pagina_principal')
                    resposta.status_code = 303

                    return resposta

                form.add_error(
                    None,
                    'E-mail ou senha incorretos.'
                )

            except Usuario.DoesNotExist:
                form.add_error(
                    None,
                    'E-mail ou senha incorretos.'
                )

    return render(request, 'core/login.html', {'form': form})


def pagina_principal(request):
    pets = Animal.objects.filter(
        situacao='disponivel'
    ).select_related('instituicao').order_by('-id')[:4] # limita o resultado do animal aos 4 primeiros, decrescente.

    return render(request, 'core/pagina_principal.html', {
        'pets': pets,
    })