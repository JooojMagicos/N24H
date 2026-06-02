from ninja import NinjaAPI
from .models import *
from .schemas import *

api = NinjaAPI()

@api.get('/equipes', response=EquipeSchema)
def listar_equipes(request):
    return Equipe.objects.all()

@api.get('/pilotos', response=PilotoSchema)
def listar_pilotos(request):
    return Piloto.objects.all()