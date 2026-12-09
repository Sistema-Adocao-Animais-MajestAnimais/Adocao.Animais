from django.db import models

# Create your models here.
class Agendamento(models.Model):
    SITUACOES = [
        ('pendente', 'Pendente'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado'),
        ('concluido', 'Concluído'),
    ]

    usuario = models.ForeignKey(
        'core.Usuario',
        on_delete=models.CASCADE,
        related_name='agendamentos'
    )
    animal = models.ForeignKey(
        'consultas.Animal',
        on_delete=models.CASCADE,
        related_name='agendamentos'
    )
    data = models.DateField()
    horario = models.TimeField()
    telefone = models.CharField(max_length=20, default='')
    mensagem = models.TextField(blank=True, default='')
    situacao = models.CharField(
        max_length=20,
        choices=SITUACOES,
        default='pendente'
    )

    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'core_agendamento'
        constraints = [
            models.UniqueConstraint(
                fields=['animal', 'data', 'horario'],
                name='agendamento_unico_por_animal_data_horario'
            )
        ]

    def __str__(self):
        return f'{self.animal.nome} - {self.data} {self.horario}'





class Conversa(models.Model):
    usuario = models.ForeignKey(
        'core.Usuario',
        on_delete=models.CASCADE,
        related_name='conversas'
    )
    instituicao = models.ForeignKey(
        'consultas.Instituicao',
        on_delete=models.CASCADE,
        related_name='conversas'
    )
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'core_conversa'
        unique_together = ('usuario', 'instituicao')

    def __str__(self):
        return f'{self.usuario.nome} - {self.instituicao.nome}'


class Mensagem(models.Model):
    conversa = models.ForeignKey(
        Conversa,
        on_delete=models.CASCADE,
        related_name='mensagens'
    )
    remetente = models.ForeignKey(
        'core.Usuario',
        on_delete=models.CASCADE,
        related_name='mensagens_enviadas'
    )
    conteudo = models.TextField(max_length=2000)
    enviada_em = models.DateTimeField(auto_now_add=True)
    lida = models.BooleanField(default=False)

    class Meta:
        db_table = 'core_mensagem'
        ordering = ['enviada_em']

    def __str__(self):
        return f'Mensagem de {self.remetente.nome}'


class Notificacao(models.Model):
    CATEGORIAS = [
        ('agendamento', 'Agendamento'),
        ('mensagem', 'Mensagem'),
        ('animal', 'Animal'),
        ('conta', 'Conta'),
    ]

    usuario = models.ForeignKey(
        'core.Usuario',
        on_delete=models.CASCADE,
        related_name='notificacoes'
    )
    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    categoria = models.CharField(
        max_length=20,
        choices=CATEGORIAS
    )
    criada_em = models.DateTimeField(auto_now_add=True)
    lida = models.BooleanField(default=False)

    class Meta:
        db_table = 'core_notificacao'
        ordering = ['-criada_em']

    def __str__(self):
        return self.titulo