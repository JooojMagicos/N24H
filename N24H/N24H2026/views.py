from django.shortcuts import render
from django.http import HttpResponse
from .models import Equipe


def index(request):
    return HttpResponse("Hello, world!")


def teste(request):
    linhas = []
    for e in Equipe.objects.exclude(numero=999).order_by('numero').prefetch_related('pilotos', 'categorias'):
        pilotos = ", ".join(p.nome for p in e.pilotos.all()) or "—"
        categorias = ", ".join(c.nome for c in e.categorias.all()) or "—"
        carro = e.carro.nome if e.carro else "—"
        linhas.append(f"#{e.numero} {e.nome} | Carro: {carro} | Categoria: {categorias} | Pilotos: {pilotos}")
    return HttpResponse("<br>".join(linhas))
