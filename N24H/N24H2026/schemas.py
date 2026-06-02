from ninja import Schema

class CarroSchema(Schema):
    id: int
    nome: str
    
class PilotoSchema(Schema):
    id: int
    nome: str
    numero: int


class EquipeSchema(Schema):
    id: int
    nome: str
    numero: int
    carro: CarroSchema
    pilotos: list[PilotoSchema] = []

class CategoriaSchema(Schema):
    id: int
    nome: str
    carros: list[CarroSchema] = []

class EquipeCreateSchema(Schema):
    nome: str
    numero: int
    carro_id: int

