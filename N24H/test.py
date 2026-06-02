import os, django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "N24H.settings")  # ajuste!
django.setup()

from N24H2026.models import Categoria, Carro, Piloto, Equipe  # ajuste!

# antes
print("Equipes no banco ANTES:", Equipe.objects.count())

# tenta salvar UMA equipe de teste, com erro visível
try:
    c = Carro.objects.create(nome="TESTE CARRO")
    e = Equipe.objects.create(nome="TESTE EQUIPE", numero=999, carro=c)
    print("Salvou equipe de teste OK, id =", e.id)
except Exception as ex:
    import traceback
    traceback.print_exc()

print("Equipes no banco DEPOIS:", Equipe.objects.count())