# Create your tests here.
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model

from usuarios.forms import (
    CadastroUsuarioForm,
    CadastroInstituicaoForm,
    PerfilUsuarioForm,
)
from consultas.models import Instituicao


Usuario = get_user_model()


class CadastroUsuarioFormTest(TestCase):
    """Testes unitários do formulário de cadastro de usuário."""

    def dados_validos(self):
        return {
            'nome': 'Maria Silva',
            'cpf': '52998224725',
            'email': 'maria@email.com',
            'senha': 'senha12345',
            'confirmar_senha': 'senha12345',
        }

    def test_cadastro_usuario_com_dados_validos(self):
        form = CadastroUsuarioForm(data=self.dados_validos())

        self.assertTrue(form.is_valid())

    def test_cadastro_usuario_com_cpf_invalido(self):
        dados = self.dados_validos()
        dados['cpf'] = '11111111111'

        form = CadastroUsuarioForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('cpf', form.errors)

    def test_cadastro_usuario_com_email_invalido(self):
        dados = self.dados_validos()
        dados['email'] = 'email_invalido'

        form = CadastroUsuarioForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_cadastro_usuario_com_senha_menor_que_oito_caracteres(self):
        dados = self.dados_validos()
        dados['senha'] = '1234567'
        dados['confirmar_senha'] = '1234567'

        form = CadastroUsuarioForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('senha', form.errors)

    def test_cadastro_usuario_com_senhas_diferentes(self):
        dados = self.dados_validos()
        dados['confirmar_senha'] = 'senha99999'

        form = CadastroUsuarioForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('confirmar_senha', form.errors)

    def test_cadastro_usuario_com_cpf_ja_cadastrado(self):
        dados = self.dados_validos()

        Usuario.objects.create_user(
            username='outro@email.com',
            nome='Outro usuário',
            cpf='529.982.247-25',
            email='outro@email.com',
            password='senha12345'
        )

        form = CadastroUsuarioForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('cpf', form.errors)

    def test_cadastro_usuario_com_email_ja_cadastrado(self):
        dados = self.dados_validos()

        Usuario.objects.create_user(
            username='maria@email.com',
            nome='Outra Maria',
            cpf='111.444.777-35',
            email='maria@email.com',
            password='senha12345'
        )

        form = CadastroUsuarioForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)


class CadastroUsuarioViewTest(TestCase):
    """Testes de integração da view de cadastro de usuário."""

    def dados_validos(self):
        return {
            'nome': 'Maria Silva',
            'cpf': '52998224725',
            'email': 'maria@email.com',
            'senha': 'senha12345',
            'confirmar_senha': 'senha12345',
        }

    def test_cadastro_usuario_com_sucesso(self):
        resposta = self.client.post(
            reverse('cadastro_usuario'),
            data=self.dados_validos()
        )

        self.assertEqual(resposta.status_code, 302)
        self.assertTrue(
            Usuario.objects.filter(email='maria@email.com').exists()
        )
        self.assertTrue(
            '_auth_user_id' in self.client.session
        )

    def test_cadastro_usuario_com_dados_invalidos(self):
        dados = self.dados_validos()
        dados['cpf'] = '11111111111'

        resposta = self.client.post(
            reverse('cadastro_usuario'),
            data=dados
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertFalse(
            Usuario.objects.filter(email='maria@email.com').exists()
        )

    def test_cadastro_usuario_com_email_duplicado(self):
        Usuario.objects.create_user(
            username='maria@email.com',
            nome='Maria Antiga',
            cpf='529.982.247-25',
            email='maria@email.com',
            password='senha12345'
        )

        dados = self.dados_validos()
        dados['cpf'] = '111.444.777-35'

        resposta = self.client.post(
            reverse('cadastro_usuario'),
            data=dados
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(Usuario.objects.count(), 1)


class CadastroInstituicaoFormTest(TestCase):
    """Testes unitários do formulário de cadastro de ONG."""

    def dados_validos(self):
        return {
            'nome_instituicao': 'ONG Amigo Animal',
            'cnpj': '11.222.333/0001-81',
            'email': 'contato@ong.com',
            'telefone': '88999998888',
            'cidade': 'Fortaleza',
            'endereco': 'Rua das Flores, 100',
            'descricao': 'Instituição de proteção animal.',
        }

    def test_cadastro_instituicao_com_dados_validos(self):
        form = CadastroInstituicaoForm(data=self.dados_validos())

        self.assertTrue(form.is_valid())

    def test_cadastro_instituicao_com_cnpj_invalido(self):
        dados = self.dados_validos()
        dados['cnpj'] = '11111111111111'

        form = CadastroInstituicaoForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('cnpj', form.errors)

    def test_cadastro_instituicao_com_email_invalido(self):
        dados = self.dados_validos()
        dados['email'] = 'email_invalido'

        form = CadastroInstituicaoForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_cadastro_instituicao_com_telefone_invalido(self):
        dados = self.dados_validos()
        dados['telefone'] = '12345'

        form = CadastroInstituicaoForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('telefone', form.errors)

    def test_cadastro_instituicao_com_cnpj_duplicado(self):
        dados = self.dados_validos()

        Instituicao.objects.create(
            nome='ONG Existente',
            cnpj='11.222.333/0001-81',
            email='existente@ong.com',
            telefone='88988887777',
            cidade='Fortaleza',
            endereco='Rua A, 10',
            descricao='ONG já cadastrada.'
        )

        form = CadastroInstituicaoForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('cnpj', form.errors)

    def test_cadastro_instituicao_com_email_duplicado(self):
        dados = self.dados_validos()

        Instituicao.objects.create(
            nome='ONG Existente',
            cnpj='11.222.333/0001-81',
            email='contato@ong.com',
            telefone='88988887777',
            cidade='Fortaleza',
            endereco='Rua A, 10',
            descricao='ONG já cadastrada.'
        )

        dados['cnpj'] = '33.333.333/0001-91'

        form = CadastroInstituicaoForm(data=dados)

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)


class PerfilUsuarioFormTest(TestCase):
    """Testes unitários do formulário de edição de perfil."""

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='maria@email.com',
            nome='Maria Silva',
            cpf='529.982.247-25',
            email='maria@email.com',
            password='senha12345'
        )

    def test_edicao_perfil_com_dados_validos(self):
        dados = {
            'nome': 'Maria Oliveira',
            'email': 'maria.nova@email.com',
        }

        form = PerfilUsuarioForm(
            data=dados,
            usuario=self.usuario
        )

        self.assertTrue(form.is_valid())

    def test_edicao_perfil_com_email_de_outro_usuario(self):
        Usuario.objects.create_user(
            username='joao@email.com',
            nome='João Silva',
            cpf='111.444.777-35',
            email='joao@email.com',
            password='senha12345'
        )

        dados = {
            'nome': 'Maria Silva',
            'email': 'joao@email.com',
        }

        form = PerfilUsuarioForm(
            data=dados,
            usuario=self.usuario
        )

        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    def test_edicao_perfil_com_nome_vazio(self):
        dados = {
            'nome': '',
            'email': 'maria@email.com',
        }

        form = PerfilUsuarioForm(
            data=dados,
            usuario=self.usuario
        )

        self.assertFalse(form.is_valid())
        self.assertIn('nome', form.errors)


class PerfilUsuarioViewTest(TestCase):
    """Testes de integração da view de perfil."""

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='maria@email.com',
            nome='Maria Silva',
            cpf='529.982.247-25',
            email='maria@email.com',
            password='senha12345'
        )

    def test_acesso_perfil_sem_autenticacao(self):
        resposta = self.client.get(
            reverse('perfil_usuario')
        )

        self.assertEqual(resposta.status_code, 302)
        self.assertTrue(
            resposta.url.startswith(reverse('login'))
        )

    def test_acesso_perfil_com_autenticacao(self):
        self.client.force_login(self.usuario)

        resposta = self.client.get(
            reverse('perfil_usuario')
        )

        self.assertEqual(resposta.status_code, 200)

    def test_atualizacao_perfil_com_sucesso(self):
        self.client.force_login(self.usuario)

        resposta = self.client.post(
            reverse('perfil_usuario'),
            data={
                'nome': 'Maria Oliveira',
                'email': 'maria.nova@email.com',
            }
        )

        self.assertEqual(resposta.status_code, 200)

        self.usuario.refresh_from_db()

        self.assertEqual(self.usuario.nome, 'Maria Oliveira')
        self.assertEqual(
            self.usuario.email,
            'maria.nova@email.com'
        )

    def test_atualizacao_perfil_com_email_de_outro_usuario(self):
        Usuario.objects.create_user(
            username='joao@email.com',
            nome='João Silva',
            cpf='111.444.777-35',
            email='joao@email.com',
            password='senha12345'
        )

        self.client.force_login(self.usuario)

        resposta = self.client.post(
            reverse('perfil_usuario'),
            data={
                'nome': 'Maria Silva',
                'email': 'joao@email.com',
            }
        )

        self.assertEqual(resposta.status_code, 200)

        self.usuario.refresh_from_db()

        self.assertEqual(
            self.usuario.email,
            'maria@email.com'
        )


class LogoutUsuarioViewTest(TestCase):
    """Testes de integração da funcionalidade de logout."""

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='maria@email.com',
            nome='Maria Silva',
            cpf='529.982.247-25',
            email='maria@email.com',
            password='senha12345'
        )

    def test_logout_encerrar_sessao(self):
        self.client.force_login(self.usuario)

        resposta = self.client.get(
            reverse('logout')
        )

        self.assertEqual(resposta.status_code, 302)
        self.assertNotIn(
            '_auth_user_id',
            self.client.session
        )

    def test_logout_redirecionar_para_login(self):
        self.client.force_login(self.usuario)

        resposta = self.client.get(
            reverse('logout')
        )

        self.assertRedirects(
            resposta,
            reverse('login'),
            fetch_redirect_response=False
        )