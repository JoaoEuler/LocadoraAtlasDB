from db import carros
from bson.objectid import ObjectId
from pprint import pprint

def insert_carro(modelo,placa,ano):
    carro = {
        'modelo': modelo,
        'placa': placa,
        'ano': ano,
        'disponivel': True,
        'locacoes_relacionadas': []
    }
    carros.insert_one(carro)

def listar_carros():
    for crr in carros.find():
        print(crr)

def atualizar(placa,status):
    carros.update_one(
        {'placa': placa},
        {'$set': {'disponivel': status}}
    )

def delete_carro(placa):
    carros.delete_one({'placa': placa})