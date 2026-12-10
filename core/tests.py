from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from core.forms import LoginForm


Usuario = get_user_model()


class LoginFormTest(TestCase):
    """Testes do formulário de login."""

    def test_formulario_com_dados_validos(self):
        form = LoginForm(data={
            'email': 'usuario@email.com',
            'senha': 'Senha123'
        })

        self.assertTrue(form.is_valid())

    def test_formulario_com_email_invalido(self):
        form = LoginForm(data={
            'email': 'email-invalido',
            'senha': 'Senha123'
        })

        self.assertFalse(form.is_valid())

    def test_formulario_sem_preencher_campos(self):
        form = LoginForm(data={})

        self.assertFalse(form.is_valid())


class LoginViewTest(TestCase):
    """Testes da funcionalidade de login."""

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário de Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.url_login = reverse('login')

    def test_acessar_pagina_de_login(self):
        resposta = self.client.get(self.url_login)

        self.assertEqual(resposta.status_code, 200)

    def test_login_com_credenciais_validas(self):
        resposta = self.client.post(self.url_login, {
            'email': 'usuario@email.com',
            'senha': 'Senha123'
        })

        self.assertEqual(resposta.status_code, 303)
        self.assertRedirects(
            resposta,
            reverse('pagina_principal'),
            status_code=303
        )
        self.assertTrue('_auth_user_id' in self.client.session)

    def test_login_com_senha_incorreta(self):
        resposta = self.client.post(self.url_login, {
            'email': 'usuario@email.com',
            'senha': 'SenhaErrada'
        })

        self.assertEqual(resposta.status_code, 200)
        self.assertFalse('_auth_user_id' in self.client.session)

    def test_login_com_email_nao_cadastrado(self):
        resposta = self.client.post(self.url_login, {
            'email': 'naoexiste@email.com',
            'senha': 'Senha123'
        })

        self.assertEqual(resposta.status_code, 200)
        self.assertFalse('_auth_user_id' in self.client.session)

    def test_login_com_email_invalido(self):
        resposta = self.client.post(self.url_login, {
            'email': 'email-invalido',
            'senha': 'Senha123'
        })

        self.assertEqual(resposta.status_code, 200)
        self.assertFalse('_auth_user_id' in self.client.session)
