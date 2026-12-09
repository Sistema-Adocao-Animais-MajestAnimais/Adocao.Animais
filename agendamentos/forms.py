from django import forms

class AgendamentoForm(forms.Form):
    PERIODOS = [
        ('manha', 'Manhã'),
        ('tarde', 'Tarde'),
    ]

    data = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        error_messages={
        'required': 'Por favor, informe a data desejada.',
        'invalid': 'Informe uma data válida.'
        }
        
    )

    periodo = forms.ChoiceField(
        choices=PERIODOS,
        error_messages={
        'required': 'Por favor, selecione um período.',
        'invalid_choice': 'Selecione um período válido.'
        }
    )

    telefone = forms.CharField(
    max_length=20,
    error_messages={
        'required': 'Por favor, informe seu telefone.'
        }
    )

    mensagem = forms.CharField(
        required=False,
        widget=forms.Textarea()
    )

    consentimento = forms.BooleanField(
    required=True,
    error_messages={
        'required': 'É necessário aceitar o consentimento para continuar.'
        }
    )   

class MensagemForm(forms.Form):
    conteudo = forms.CharField(
        max_length=2000,
        widget=forms.Textarea(attrs={
            'placeholder': 'Digite sua mensagem...',
            'rows': 3
        })
    )
