from db import locacoes, clientes, carros
from bson.objectid import ObjectId
from pprint import pprint

def criar_locacao(cpf_cliente, placa_carro, dias, valor_diaria):
    total = dias * valor_diaria
    locacao = {
        "cliente_cpf": cpf_cliente,
        "carro_placa": placa_carro,
        "dias": dias,
        "valor_diaria": valor_diaria,
        "valor_total": total
    }

    VerifCliente = clientes.find_one({"cpf": cpf_cliente})
    VerifCarro = carros.find_one({"placa": placa_carro, "disponivel": True})

    if not VerifCliente:
        print("Cliente não encontrado.")
        return

    if not VerifCarro:
        print("Carro não disponível ou não encontrado.")
        return
        
    resultado = locacoes.insert_one(locacao)

    clientes.update_one(
        {"cpf": cpf_cliente},
        {"$push": {"historico_locacoes": resultado.inserted_id}}
    )
    carros.update_one(
        {"placa": placa_carro},
        {
            "$push": {"locacoes_relacionadas": resultado.inserted_id},
            '$set': {'disponivel': False}
            })

def listar_locacoes():
    for lcc in locacoes.find():
        print(lcc)

def delete_locacao(id_locacao):
    locacoes.delete_one({"_id": ObjectId(id_locacao)})
