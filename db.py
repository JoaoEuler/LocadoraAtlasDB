from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from pprint import pprint


uri = 'mongodb+srv://aulabd:123@cluster0.ut0t6ps.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0'
cliente = MongoClient(uri, server_api=ServerApi('1'))

banco_dados = cliente['locadora']

clientes = banco_dados['clientes']
carros = banco_dados['carros']
locacoes = banco_dados['locacoes']