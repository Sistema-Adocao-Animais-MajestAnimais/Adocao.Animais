
from datetime import date, time

from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction

from consultas.models import Animal, Instituicao
from .models import Agendamento, Conversa, Mensagem, Notificacao
from .forms import AgendamentoForm, MensagemForm


Usuario = get_user_model()


class AgendamentoModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.animal = Animal.objects.create(
            nome='Rex',
            especie='cachorro',
            instituicao=self.instituicao
        )

        self.agendamento = Agendamento.objects.create(
            usuario=self.usuario,
            animal=self.animal,
            data=date(2027, 5, 20),
            horario=time(10, 0),
            telefone='11999999999'
        )

    def test_criar_agendamento(self):
        self.assertEqual(self.agendamento.animal.nome, 'Rex')

    def test_situacao_padrao_pendente(self):
        self.assertEqual(self.agendamento.situacao, 'pendente')

    def test_representacao_agendamento(self):
        self.assertEqual(
            str(self.agendamento),
            'Rex - 2027-05-20 10:00:00'
        )

    def test_impedir_agendamento_duplicado(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Agendamento.objects.create(
                    usuario=self.usuario,
                    animal=self.animal,
                    data=date(2027, 5, 20),
                    horario=time(10, 0),
                    telefone='11888888888'
                )


class ConversaModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.conversa = Conversa.objects.create(
            usuario=self.usuario,
            instituicao=self.instituicao
        )

    def test_criar_conversa(self):
        self.assertEqual(
            self.conversa.instituicao.nome,
            'ONG Patinhas'
        )

    def test_representacao_conversa(self):
        self.assertEqual(
            str(self.conversa),
            'Usuário Teste - ONG Patinhas'
        )

    def test_impedir_conversa_duplicada(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Conversa.objects.create(
                    usuario=self.usuario,
                    instituicao=self.instituicao
                )


class MensagemModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.conversa = Conversa.objects.create(
            usuario=self.usuario,
            instituicao=self.instituicao
        )

        self.mensagem = Mensagem.objects.create(
            conversa=self.conversa,
            remetente=self.usuario,
            conteudo='Olá, gostaria de saber sobre o animal.'
        )

    def test_criar_mensagem(self):
        self.assertEqual(
            self.mensagem.conteudo,
            'Olá, gostaria de saber sobre o animal.'
        )

    def test_mensagem_comeca_nao_lida(self):
        self.assertFalse(self.mensagem.lida)

    def test_representacao_mensagem(self):
        self.assertEqual(
            str(self.mensagem),
            'Mensagem de Usuário Teste'
        )


class NotificacaoModelTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.notificacao = Notificacao.objects.create(
            usuario=self.usuario,
            titulo='Novo agendamento',
            descricao='Seu agendamento foi registrado.',
            categoria='agendamento'
        )

    def test_criar_notificacao(self):
        self.assertEqual(
            self.notificacao.titulo,
            'Novo agendamento'
        )

    def test_notificacao_comeca_nao_lida(self):
        self.assertFalse(self.notificacao.lida)

    def test_representacao_notificacao(self):
        self.assertEqual(
            str(self.notificacao),
            'Novo agendamento'
        )


class AgendamentoFormTest(TestCase):

    def dados_validos(self):
        return {
            'data': '2027-05-20',
            'periodo': 'manha',
            'telefone': '11999999999',
            'mensagem': 'Gostaria de conhecer o animal.',
            'consentimento': 'on'
        }

    def test_formulario_valido(self):
        form = AgendamentoForm(data=self.dados_validos())

        self.assertTrue(form.is_valid())

    def test_formulario_sem_data(self):
        dados = self.dados_validos()
        dados['data'] = ''

        form = AgendamentoForm(data=dados)

        self.assertFalse(form.is_valid())

    def test_formulario_sem_periodo(self):
        dados = self.dados_validos()
        dados['periodo'] = ''

        form = AgendamentoForm(data=dados)

        self.assertFalse(form.is_valid())

    def test_formulario_com_periodo_invalido(self):
        dados = self.dados_validos()
        dados['periodo'] = 'noite'

        form = AgendamentoForm(data=dados)

        self.assertFalse(form.is_valid())

    def test_formulario_sem_telefone(self):
        dados = self.dados_validos()
        dados['telefone'] = ''

        form = AgendamentoForm(data=dados)

        self.assertFalse(form.is_valid())

    def test_formulario_sem_consentimento(self):
        dados = self.dados_validos()
        dados.pop('consentimento')

        form = AgendamentoForm(data=dados)

        self.assertFalse(form.is_valid())


class MensagemFormTest(TestCase):

    def test_formulario_mensagem_valido(self):
        form = MensagemForm(data={
            'conteudo': 'Olá, gostaria de mais informações.'
        })

        self.assertTrue(form.is_valid())

    def test_formulario_mensagem_vazio(self):
        form = MensagemForm(data={
            'conteudo': ''
        })

        self.assertFalse(form.is_valid())

    def test_mensagem_acima_do_limite(self):
        form = MensagemForm(data={
            'conteudo': 'A' * 2001
        })

        self.assertFalse(form.is_valid())


class AgendamentoViewsTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.animal = Animal.objects.create(
            nome='Rex',
            especie='cachorro',
            instituicao=self.instituicao
        )

        self.agendamento = Agendamento.objects.create(
            usuario=self.usuario,
            animal=self.animal,
            data=date(2027, 5, 20),
            horario=time(10, 0),
            telefone='11999999999'
        )

    def fazer_login(self):
        self.client.login(
            username='usuario@email.com',
            password='Senha123'
        )

    def test_usuario_nao_logado_nao_pode_agendar(self):
        resposta = self.client.get(
            reverse('agendar_visita', args=[self.animal.id])
        )

        self.assertRedirects(
            resposta,
            f"{reverse('login')}?next={reverse('agendar_visita', args=[self.animal.id])}"
        )

    def test_acessar_pagina_de_agendamento(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agendar_visita', args=[self.animal.id])
        )

        self.assertEqual(resposta.status_code, 200)

    def test_agendar_visita_com_dados_validos(self):
        self.fazer_login()

        resposta = self.client.post(
            reverse('agendar_visita', args=[self.animal.id]),
            {
                'data': '2027-05-21',
                'periodo': 'manha',
                'telefone': '11999999999',
                'mensagem': 'Gostaria de conhecer o Rex.',
                'consentimento': 'on'
            }
        )

        agendamento = Agendamento.objects.get(
            data=date(2027, 5, 21)
        )

        self.assertRedirects(
            resposta,
            reverse('agend_completo', args=[agendamento.id])
        )

        self.assertEqual(agendamento.horario, time(10, 0))

    def test_agendar_visita_no_periodo_da_tarde(self):
        self.fazer_login()

        self.client.post(
            reverse('agendar_visita', args=[self.animal.id]),
            {
                'data': '2027-05-22',
                'periodo': 'tarde',
                'telefone': '11999999999',
                'mensagem': '',
                'consentimento': 'on'
            }
        )

        agendamento = Agendamento.objects.get(
            data=date(2027, 5, 22)
        )

        self.assertEqual(agendamento.horario, time(15, 0))

    def test_agendar_animal_inexistente(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agendar_visita', args=[9999])
        )

        self.assertEqual(resposta.status_code, 404)

    def test_acessar_lista_de_agendamentos(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agendamentos')
        )

        self.assertEqual(resposta.status_code, 200)

    def test_listar_agendamentos_do_usuario(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agendamentos')
        )

        self.assertEqual(
            len(resposta.context['agendamentos']),
            1
        )

    def test_contar_agendamentos(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agendamentos')
        )

        self.assertEqual(resposta.context['total_count'], 1)
        self.assertEqual(resposta.context['proximos_count'], 1)
        self.assertEqual(resposta.context['cancelados_count'], 0)

    def test_acessar_agendamento_completo(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agend_completo', args=[self.agendamento.id])
        )

        self.assertEqual(resposta.status_code, 200)

    def test_impedir_acesso_a_agendamento_de_outro_usuario(self):
        outro_usuario = Usuario.objects.create_user(
            username='outro@email.com',
            nome='Outro Usuário',
            cpf='11144477735',
            email='outro@email.com',
            password='Senha123'
        )

        self.client.login(
            username='outro@email.com',
            password='Senha123'
        )

        resposta = self.client.get(
            reverse('agend_completo', args=[self.agendamento.id])
        )

        self.assertEqual(resposta.status_code, 404)

    def test_cancelar_agendamento(self):
        self.fazer_login()

        resposta = self.client.post(
            reverse('agend_completo', args=[self.agendamento.id]),
            {'cancelar_agendamento': '1'}
        )

        self.agendamento.refresh_from_db()

        self.assertEqual(self.agendamento.situacao, 'cancelado')
        self.assertRedirects(
            resposta,
            reverse('agendamentos') + '?aba=cancelled'
        )

    def test_agendamento_inexistente(self):
        self.fazer_login()

        resposta = self.client.get(
            reverse('agend_completo', args=[9999])
        )

        self.assertEqual(resposta.status_code, 404)


class MensagensViewsTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.conversa = Conversa.objects.create(
            usuario=self.usuario,
            instituicao=self.instituicao
        )

    def test_acessar_mensagens(self):
        self.client.login(
            username='usuario@email.com',
            password='Senha123'
        )

        resposta = self.client.get(reverse('mensagens'))

        self.assertEqual(resposta.status_code, 200)

    def test_listar_conversas_do_usuario(self):
        self.client.login(
            username='usuario@email.com',
            password='Senha123'
        )

        resposta = self.client.get(reverse('mensagens'))

        self.assertEqual(
            len(resposta.context['conversas']),
            1
        )

    def test_usuario_nao_logado_nao_acessa_mensagens(self):
        resposta = self.client.get(reverse('mensagens'))

        self.assertRedirects(
            resposta,
            f"{reverse('login')}?next={reverse('mensagens')}"
        )


class NotificacoesViewsTest(TestCase):

    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username='usuario@email.com',
            nome='Usuário Teste',
            cpf='52998224725',
            email='usuario@email.com',
            password='Senha123'
        )

        self.notificacao_lida = Notificacao.objects.create(
            usuario=self.usuario,
            titulo='Mensagem recebida',
            descricao='Você recebeu uma mensagem.',
            categoria='mensagem',
            lida=True
        )

        self.notificacao_nao_lida = Notificacao.objects.create(
            usuario=self.usuario,
            titulo='Novo agendamento',
            descricao='Você tem um novo agendamento.',
            categoria='agendamento',
            lida=False
        )

    def test_acessar_notificacoes(self):
        self.client.login(
            username='usuario@email.com',
            password='Senha123'
        )

        resposta = self.client.get(reverse('notificacoes'))

        self.assertEqual(resposta.status_code, 200)

    def test_contar_notificacoes(self):
        self.client.login(
            username='usuario@email.com',
            password='Senha123'
        )

        resposta = self.client.get(reverse('notificacoes'))

        self.assertEqual(resposta.context['total'], 2)
        self.assertEqual(resposta.context['nao_lidas'], 1)
        self.assertEqual(resposta.context['lidas'], 1)

    def test_usuario_nao_logado_nao_acessa_notificacoes(self):
        resposta = self.client.get(reverse('notificacoes'))

        self.assertRedirects(
            resposta,
            f"{reverse('login')}?next={reverse('notificacoes')}"
        )
