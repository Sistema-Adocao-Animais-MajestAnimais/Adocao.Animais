from django.test import TestCase
from django.urls import reverse
from django.http import Http404

from .models import Animal, Instituicao


class InstituicaoModelTest(TestCase):

    def setUp(self):
        self.instituicao = Instituicao.objects.create(
            nome='ONG Amigos dos Animais',
            cnpj='11.222.333/0001-81',
            descricao='Instituição de proteção animal.',
            email='ong@email.com',
            telefone='11999999999',
            cidade='São Paulo',
            endereco='Rua dos Animais, 100'
        )

    def test_criar_instituicao(self):
        self.assertEqual(self.instituicao.nome, 'ONG Amigos dos Animais')

    def test_representacao_instituicao(self):
        self.assertEqual(
            str(self.instituicao),
            'ONG Amigos dos Animais'
        )


class AnimalModelTest(TestCase):

    def setUp(self):
        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas',
            cidade='São Paulo'
        )

        self.animal = Animal.objects.create(
            nome='Rex',
            especie='cachorro',
            descricao='Cachorro dócil.',
            caracteristicas='Brincalhão',
            raca='Vira-lata',
            idade=3,
            instituicao=self.instituicao
        )

    def test_criar_animal(self):
        self.assertEqual(self.animal.nome, 'Rex')

    def test_situacao_padrao_disponivel(self):
        self.assertEqual(self.animal.situacao, 'disponivel')

    def test_representacao_animal(self):
        self.assertEqual(str(self.animal), 'Rex')

    def test_animal_vinculado_a_instituicao(self):
        self.assertEqual(
            self.animal.instituicao,
            self.instituicao
        )

    def test_excluir_instituicao_exclui_animais(self):
        self.instituicao.delete()

        self.assertFalse(
            Animal.objects.filter(nome='Rex').exists()
        )


class PesquisaPetsViewTest(TestCase):

    def setUp(self):
        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas',
            cidade='São Paulo'
        )

        self.animal = Animal.objects.create(
            nome='Rex',
            especie='cachorro',
            caracteristicas='Brincalhão',
            instituicao=self.instituicao
        )

        self.outro_animal = Animal.objects.create(
            nome='Mimi',
            especie='gato',
            caracteristicas='Calmo',
            instituicao=self.instituicao
        )

    def test_acessar_pesquisa_pets(self):
        resposta = self.client.get(
            reverse('pesquisa_pets')
        )

        self.assertEqual(resposta.status_code, 200)

    def test_listar_todos_os_animais(self):
        resposta = self.client.get(
            reverse('pesquisa_pets')
        )

        self.assertEqual(len(resposta.context['pets']), 2)

    def test_pesquisar_animal_por_nome(self):
        resposta = self.client.get(
            reverse('pesquisa_pets'),
            {'q': 'Rex'}
        )

        self.assertEqual(len(resposta.context['pets']), 1)
        self.assertEqual(
            resposta.context['pets'][0].nome,
            'Rex'
        )

    def test_pesquisar_animal_por_especie(self):
        resposta = self.client.get(
            reverse('pesquisa_pets'),
            {'q': 'gato'}
        )

        self.assertEqual(len(resposta.context['pets']), 1)

    def test_pesquisar_animal_por_instituicao(self):
        resposta = self.client.get(
            reverse('pesquisa_pets'),
            {'q': 'Patinhas'}
        )

        self.assertEqual(len(resposta.context['pets']), 2)

    def test_pesquisa_sem_resultados(self):
        resposta = self.client.get(
            reverse('pesquisa_pets'),
            {'q': 'AnimalInexistente'}
        )

        self.assertEqual(len(resposta.context['pets']), 0)


class PesquisaInstituicoesViewTest(TestCase):

    def setUp(self):
        self.instituicao1 = Instituicao.objects.create(
            nome='ONG Amigos',
            cidade='São Paulo',
            descricao='Proteção de cães e gatos.'
        )

        self.instituicao2 = Instituicao.objects.create(
            nome='ONG Esperança',
            cidade='Rio de Janeiro',
            descricao='Acolhimento de animais.'
        )

    def test_acessar_pesquisa_instituicoes(self):
        resposta = self.client.get(
            reverse('pesquisa_instituicoes')
        )

        self.assertEqual(resposta.status_code, 200)

    def test_listar_todas_as_instituicoes(self):
        resposta = self.client.get(
            reverse('pesquisa_instituicoes')
        )

        self.assertEqual(
            len(resposta.context['instituicoes']),
            2
        )

    def test_pesquisar_instituicao_por_nome(self):
        resposta = self.client.get(
            reverse('pesquisa_instituicoes'),
            {'q': 'Amigos'}
        )

        self.assertEqual(
            len(resposta.context['instituicoes']),
            1
        )

    def test_pesquisar_instituicao_por_cidade(self):
        resposta = self.client.get(
            reverse('pesquisa_instituicoes'),
            {'q': 'Rio de Janeiro'}
        )

        self.assertEqual(
            len(resposta.context['instituicoes']),
            1
        )

    def test_pesquisar_instituicao_por_descricao(self):
        resposta = self.client.get(
            reverse('pesquisa_instituicoes'),
            {'q': 'Acolhimento'}
        )

        self.assertEqual(
            len(resposta.context['instituicoes']),
            1
        )

    def test_ordenacao_das_instituicoes_por_nome(self):
        resposta = self.client.get(
            reverse('pesquisa_instituicoes')
        )

        instituicoes = list(
            resposta.context['instituicoes']
        )

        self.assertEqual(
            [ong.nome for ong in instituicoes],
            ['ONG Amigos', 'ONG Esperança']
        )


class PerfilAnimalViewTest(TestCase):

    def setUp(self):
        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.animal = Animal.objects.create(
            nome='Rex',
            especie='cachorro',
            instituicao=self.instituicao
        )

    def test_acessar_perfil_animal(self):
        resposta = self.client.get(
            reverse(
                'perfil_animal',
                args=[self.animal.id]
            )
        )

        self.assertEqual(resposta.status_code, 200)

    def test_exibir_informacoes_do_animal(self):
        resposta = self.client.get(
            reverse(
                'perfil_animal',
                args=[self.animal.id]
            )
        )

        self.assertEqual(
            resposta.context['animal'],
            self.animal
        )

    def test_perfil_animal_inexistente(self):
        resposta = self.client.get(
            reverse('perfil_animal', args=[9999])
        )

        self.assertEqual(resposta.status_code, 404)


class PerfilOngViewTest(TestCase):

    def setUp(self):
        self.instituicao = Instituicao.objects.create(
            nome='ONG Patinhas'
        )

        self.animal_disponivel = Animal.objects.create(
            nome='Rex',
            especie='cachorro',
            instituicao=self.instituicao,
            situacao='disponivel'
        )

        self.animal_adotado = Animal.objects.create(
            nome='Mimi',
            especie='gato',
            instituicao=self.instituicao,
            situacao='adotado'
        )

    def test_acessar_perfil_ong(self):
        resposta = self.client.get(
            reverse(
                'perfil_ong',
                args=[self.instituicao.id]
            )
        )

        self.assertEqual(resposta.status_code, 200)

    def test_exibir_informacoes_da_ong(self):
        resposta = self.client.get(
            reverse(
                'perfil_ong',
                args=[self.instituicao.id]
            )
        )

        self.assertEqual(
            resposta.context['ong'],
            self.instituicao
        )

    def test_listar_apenas_animais_disponiveis(self):
        resposta = self.client.get(
            reverse(
                'perfil_ong',
                args=[self.instituicao.id]
            )
        )

        animais = resposta.context['animais']

        self.assertEqual(animais.count(), 1)
        self.assertEqual(animais.first().nome, 'Rex')

    def test_contar_animais_disponiveis(self):
        resposta = self.client.get(
            reverse(
                'perfil_ong',
                args=[self.instituicao.id]
            )
        )

        self.assertEqual(
            resposta.context['total_animais'],
            1
        )

    def test_perfil_ong_inexistente(self):
        resposta = self.client.get(
            reverse('perfil_ong', args=[9999])
        )

        self.assertEqual(resposta.status_code, 404)