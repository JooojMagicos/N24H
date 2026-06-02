from ninja import NinjaAPI, Router
from django.shortcuts import get_object_or_404
from .models import Carro, Piloto, Equipe
from .schemas import (
    CarroSchema, CarroCreateSchema,
    PilotoSchema, PilotoCreateSchema,
    EquipeSchema, EquipeCreateSchema,
)

api = NinjaAPI()

carro_router = Router()
piloto_router = Router()
equipe_router = Router()


# carro vrum vrum

@carro_router.get('', response=list[CarroSchema])
def listar_carros(request):
    return Carro.objects.all()

@carro_router.get('/{id}', response=CarroSchema)
def get_carro(request, id: int):
    return get_object_or_404(Carro, id=id)

@carro_router.post('', response=CarroSchema)
def criar_carro(request, data: CarroCreateSchema):
    return Carro.objects.create(**data.dict())

@carro_router.put('/{id}', response=CarroSchema)
def atualizar_carro(request, id: int, data: CarroCreateSchema):
    carro = get_object_or_404(Carro, id=id)
    for k, v in data.dict().items():
        setattr(carro, k, v)
    carro.save()
    return carro

@carro_router.delete('/{id}')
def apagar_carro(request, id: int):
    get_object_or_404(Carro, id=id).delete()
    return {"success": True}


# pelotos de fuego

@piloto_router.get('', response=list[PilotoSchema])
def listar_pilotos(request):
    return Piloto.objects.all()

@piloto_router.get('/{id}', response=PilotoSchema)
def get_piloto(request, id: int):
    return get_object_or_404(Piloto, id=id)

@piloto_router.post('', response=PilotoSchema)
def criar_piloto(request, data: PilotoCreateSchema):
    return Piloto.objects.create(**data.dict())

@piloto_router.put('/{id}', response=PilotoSchema)
def atualizar_piloto(request, id: int, data: PilotoCreateSchema):
    piloto = get_object_or_404(Piloto, id=id)
    for k, v in data.dict().items():
        setattr(piloto, k, v)
    piloto.save()
    return piloto

@piloto_router.delete('/{id}')
def apagar_piloto(request, id: int):
    get_object_or_404(Piloto, id=id).delete()
    return {"success": True}


# equipes

@equipe_router.get('', response=list[EquipeSchema])
def listar_equipes(request):
    return Equipe.objects.select_related('carro').prefetch_related('pilotos', 'categorias').all()

@equipe_router.get('/{id}', response=EquipeSchema)
def get_equipe(request, id: int):
    return get_object_or_404(Equipe.objects.select_related('carro').prefetch_related('pilotos', 'categorias'), id=id)

@equipe_router.post('', response=EquipeSchema)
def criar_equipe(request, data: EquipeCreateSchema):
    carro = get_object_or_404(Carro, id=data.carro_id)
    return Equipe.objects.create(nome=data.nome, numero=data.numero, carro=carro)

@equipe_router.put('/{id}', response=EquipeSchema)
def atualizar_equipe(request, id: int, data: EquipeCreateSchema):
    equipe = get_object_or_404(Equipe, id=id)
    equipe.nome = data.nome
    equipe.numero = data.numero
    equipe.carro = get_object_or_404(Carro, id=data.carro_id)
    equipe.save()
    return equipe

@equipe_router.delete('/{id}')
def apagar_equipe(request, id: int):
    get_object_or_404(Equipe, id=id).delete()
    return {"success": True}


api.add_router('/carros', carro_router, tags=['Carros'])
api.add_router('/pilotos', piloto_router, tags=['Pilotos'])
api.add_router('/equipes', equipe_router, tags=['Equipes'])
