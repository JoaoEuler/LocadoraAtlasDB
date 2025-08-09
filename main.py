from clientes import insert_cliente, listar_clientes, delete_cliente
from carros import insert_carro, listar_carros, atualizar, delete_carro
from locacoes import criar_locacao, listar_locacoes, delete_locacao

# Inserindo cliente
insert_cliente("José", "12345678901", "99999-4444")

# Inserindo carro
insert_carro("Corolla", "XYZ-1234", 2010)

# Listando clientes e carros
print("Clientes:")
listar_clientes()

print("\nCarros:")
listar_carros()

# Criando locação
criar_locacao("12345678901", "XYZ-1234", 5, 150)

# Listando locações
print("Locações:")
listar_locacoes()

# Disponibilidade atualizada
print("\nCarros:")
listar_carros()