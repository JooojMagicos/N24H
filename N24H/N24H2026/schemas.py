from ninja import Schema
from typing import Optional


class CarroSchema(Schema):
    id: int
    nome: str


class CarroCreateSchema(Schema):
    nome: str


class PilotoSchema(Schema):
    id: int
    nome: str
    nacionalidade: str


class PilotoCreateSchema(Schema):
    nome: str
    nacionalidade: str


class CategoriaSchema(Schema):
    id: int
    nome: str


class EquipeSchema(Schema):
    id: int
    nome: str
    numero: int
    carro: Optional[CarroSchema] = None
    pilotos: list[PilotoSchema] = []
    categorias: list[CategoriaSchema] = []


class EquipeCreateSchema(Schema):
    nome: str
    numero: int
    carro_id: int


EquipeSchema.model_rebuild()
