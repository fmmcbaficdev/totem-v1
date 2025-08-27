from django.shortcuts import render

from .models import Orgao, Servico


def base(request):
    return render(request, 'base.html')

def welcome_screen(request):
    return render(request, 'welcome_screen.html')

def events_by_orgao(request):
    return render(request, 'events_by_orgao.html')

def events_list(request, orgao_id):
    return render(request, 'events_list.html')

def servicos_digitais(request):
    orgaos = Orgao.objects.all()
    return render(request, 'servicos_digitais.html', {'orgaos': orgaos})

def servicos_list(request, orgao_id):
    orgao = Orgao.objects.get(id=orgao_id)
    servicos = Servico.objects.filter(orgao=orgao)
    return render(request, 'servicos_list.html', {
        'orgao': orgao,
        'servicos': servicos
    })
