from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from consultas.models import Instituicao
from .forms import CadastroUsuarioForm, CadastroInstituicaoForm, PerfilUsuarioForm

Usuario = get_user_model()
# Create your views here.
def cadastro_usuario(request):

    form = CadastroUsuarioForm(
        request.POST if request.method == 'POST' else None
    )

    if request.method == 'POST':

        if form.is_valid():

            dados = form.cleaned_data

            try:
                usuario_criado = Usuario.objects.create_user(
                    username=dados['email'],
                    nome=dados['nome'],
                    cpf=dados['cpf'],
                    email=dados['email'],
                    password=dados['senha']
                )

                login(request, usuario_criado)

            except IntegrityError:
                form.add_error(
                    None,
                    'Não foi possível concluir o cadastro. Verifique os dados.'
                )

            else:
                messages.success(
                    request,
                    'Cadastro realizado com sucesso!'
                )

                return redirect('pagina_principal')

    return render(
        request,
        'usuarios/cadastro_usuario.html',
        {'form': form}
    )



def cadastro_instituicao(request):
    form = CadastroInstituicaoForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            nome = form.cleaned_data['nome_instituicao']
            cnpj = form.cleaned_data['cnpj']
            email = form.cleaned_data['email']
            telefone = form.cleaned_data['telefone']
            cidade = form.cleaned_data['cidade']
            endereco = form.cleaned_data['endereco']
            descricao = form.cleaned_data['descricao']

            try:
                Instituicao.objects.create(
                    nome=nome,
                    cnpj=cnpj,
                    email=email,
                    telefone=telefone,
                    cidade=cidade,
                    endereco=endereco,
                    descricao=descricao
                )

            except IntegrityError:
                messages.error(
                    request,
                    'Não foi possível realizar o cadastro.'
                )
                return render(
                    request,
                    'usuarios/cadastro_instituicao.html',
                    {'form': form}
                )

            messages.success(request, 'ONG cadastrada com sucesso!')
            return redirect('pesquisa_instituicoes')

    return render(
        request,
        'usuarios/cadastro_instituicao.html',
        {'form': form}
    )

@login_required(login_url='login')
def perfil_usuario(request):
    usuario = request.user

    form = PerfilUsuarioForm(
        request.POST or None,
        usuario=usuario,
        initial={
            'nome': usuario.nome,
            'email': usuario.email
        }
    )

    mensagem = ''

    if request.method == 'POST':
        if form.is_valid():
            usuario.nome = form.cleaned_data['nome']
            usuario.email = form.cleaned_data['email']
            usuario.save()

            mensagem = 'Dados atualizados com sucesso!'

    return render(request, 'usuarios/perfil_usuario.html', {
        'usuario': usuario,
        'form': form,
        'mensagem': mensagem,
    })

def logout_usuario(request):
    logout(request)
    return redirect('login')