from django.contrib import admin
from .models import Instituicao, Animal
# Register your models here.

@admin.register(Instituicao)
class InstituicaoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cidade', 'email', 'telefone')
    search_fields = ('nome', 'cidade', 'email')
    list_filter = ('cidade',)
    ordering = ('nome',)

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = (
        'nome', 'especie', 'raca', 'idade',
        'instituicao', 'situacao',
    )
    search_fields = (
        'nome', 'raca', 'caracteristicas',
        'instituicao__nome', 'instituicao__cidade',
    )
    list_filter = ('especie', 'situacao', 'instituicao')
    list_editable = ('situacao',)
    list_select_related = ('instituicao',)
    ordering = ('nome',)
    list_per_page = 20