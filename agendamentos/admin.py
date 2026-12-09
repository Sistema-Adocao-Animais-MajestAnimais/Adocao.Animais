from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Agendamento

# Register your models here.
@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = (
        'animal', 'usuario', 'data',
        'horario', 'situacao', 'criado_em',
    )
    search_fields = (
        'animal__nome', 'usuario__nome',
        'usuario__email', 'animal__instituicao__nome',
    )
    list_filter = ('situacao', 'data')
    date_hierarchy = 'data'
    readonly_fields = ('criado_em',)
    list_select_related = ('animal', 'usuario')
    ordering = ('-data', '-horario')
    list_per_page = 20