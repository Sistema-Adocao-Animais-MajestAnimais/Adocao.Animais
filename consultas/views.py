from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.http import Http404
from .models import Animal, Instituicao
# Create your views here.

def pesquisa_pets(request):
    termo = request.GET.get('q', '').strip()

    pets = Animal.objects.filter(
    )

    if termo:
        pets = pets.filter(
            Q(nome__icontains=termo) |
            Q(especie__icontains=termo) |
            Q(caracteristicas__icontains=termo) |
            Q(instituicao__nome__icontains=termo) |
            Q(instituicao__cidade__icontains=termo)
        )

    return render(
        request,
        'consultas/pesquisa_pets.html',{'pets': pets, 'termo': termo,
        }
    )



def pesquisa_instituicoes(request):
    termo = request.GET.get('q', '').strip() # pesquisa

    instituicoes = Instituicao.objects.all() # retoma todos os registros da instituição

    if termo:
        instituicoes = instituicoes.filter(
            Q(nome__icontains=termo) |
            Q(cidade__icontains=termo) |
            Q(descricao__icontains=termo)
        )

    instituicoes = instituicoes.order_by('nome')

    return render(
        request,
        'consultas/pesquisa_instituicoes.html',{'instituicoes': instituicoes,'termo': termo,
        }
    )



def perfil_animal(request, animal_id):
    animal = Animal.objects.filter(id=animal_id
    ).select_related('instituicao').first() # first=retorna o primeiro resultado encontrado.

    if animal is None:
        raise Http404("Animal não encontrado.")

    return render(request,'consultas/animal.html',{'animal': animal}
    )


def perfil_ong(request, ong_id):

    ong = get_object_or_404(Instituicao, id=ong_id) #procura um registro banco de dados

    animais = Animal.objects.filter( #objects permite cunsultar e filter seleciona registros
        instituicao=ong, #seleciona apenas os animais vinculados à ong
        situacao='disponivel' 
    )

    total_animais = animais.count()

    return render(request, 'consultas/perfil_ong.html', {
        'ong': ong,
        'animais': animais,
        'total_animais': total_animais,
    }) #envio do template juntos com as informações