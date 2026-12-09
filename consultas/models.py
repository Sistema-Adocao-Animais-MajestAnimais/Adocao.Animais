from django.db import models
# Create your models here.


class Instituicao(models.Model):
    nome = models.CharField(max_length=150)

    cnpj = models.CharField(
        max_length=18,
        unique=True,
        null=True, # pode ficar sem valor no banco
        blank=True # permite não preenchimento do django nesse campo
    )

    descricao = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)

    cidade = models.CharField(
        max_length=100,
        blank=True
    )

    endereco = models.CharField(max_length=200, blank=True)

    class Meta:
        db_table = 'core_instituicao'

    def __str__(self):
        return self.nome


class Animal(models.Model):
    ESPECIES = [
        ('cachorro', 'Cachorro'),
        ('gato', 'Gato'),
        ('outro', 'Outro'),
    ]

    SITUACOES = [
        ('disponivel', 'Disponível para adoção'),
        ('adotado', 'Adotado'),
    ]

    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIES)
    descricao = models.TextField(blank=True)
    caracteristicas = models.TextField(blank=True)
    raca = models.CharField(max_length=100, blank=True)
    idade = models.PositiveIntegerField(null=True, blank=True)
    imagem = models.ImageField(
        upload_to='animais/',
        null=True,
        blank=True
    )
    situacao = models.CharField(
        max_length=20,
        choices=SITUACOES,
        default='disponivel' # Se não colocar nada bota isso
    )
    instituicao = models.ForeignKey(
        Instituicao,
        on_delete=models.CASCADE, # se instituição excluida os animais também
        related_name='animais'
    )

    class Meta:
        db_table = 'core_animal'

    def __str__(self):
        return self.nome