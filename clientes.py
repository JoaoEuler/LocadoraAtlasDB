from db import clientes
from bson.objectid import ObjectId
from pprint import pprint

def insert_cliente(nome,cpf,telefone):
    cliente = {
        'nome': nome,
        'cpf': cpf,
        'telefone': telefone,
        'historico_locacoes': []
    }
    clientes.insert_one(cliente)

def listar_clientes():
    for clnt in clientes.find():
        print(clnt)

def delete_cliente(cpf):
    clientes.delete_one({'cpf':cpf})