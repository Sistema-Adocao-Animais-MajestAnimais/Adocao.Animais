from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = (
        'username', 'nome', 'email', 'cpf',
        'is_staff', 'is_active',
    )
    search_fields = ('username', 'nome', 'email', 'cpf')
    list_filter = ('is_staff', 'is_active', 'is_superuser')

    fieldsets = UserAdmin.fieldsets + (
        ('Dados do Pet&Love', {
            'fields': ('nome', 'cpf'),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Dados do Pet&Love', {
            'classes': ('wide',),
            'fields': ('nome', 'cpf', 'email'),
        }),
    )
