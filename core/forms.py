from django import forms
from django.contrib.auth import get_user_model

Usuario = get_user_model()


class LoginForm(forms.Form):
    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(attrs={
            'placeholder': 'E-mail',
            'autocomplete': 'email'
        })
    )

    senha = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Senha',
            'autocomplete': 'current-password'
        })
    )