from django.db import models


# Create your models here.
class Categoria(models.Model):
    nome = models.CharField(max_length=8)

    def __str__(self):
        return self.nome


class Carro(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Piloto(models.Model):
    nome = models.CharField(max_length=100)
    nacionalidade = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Equipe(models.Model):
    nome = models.CharField(max_length=100)
    numero = models.IntegerField()
    foto = models.ImageField(upload_to='equipes/', blank=True, null=True)
    carro = models.ForeignKey(Carro, on_delete=models.CASCADE)
    pilotos = models.ManyToManyField(Piloto)
    categorias = models.ManyToManyField(Categoria)

    def __str__(self):
        return self.nome

   


