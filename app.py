from flask import Flask, render_template, request, redirect, flash
from db import clientes, carros, locacoes
from clientes import insert_cliente, listar_clientes
from carros import insert_carro, listar_carros
from locacoes import criar_locacao, listar_locacoes

app = Flask(__name__)
app.secret_key = 'chaveLocadora'

@app.route('/')
def home():
    clientes_lista = list(clientes.find())
    carros_lista = list(carros.find())
    locacoes_lista = list(locacoes.find())
    return render_template('listagem.html', clientes=clientes_lista, carros=carros_lista, locacoes=locacoes_lista)

@app.route('/cad_cliente', methods=['GET', 'POST'])
def cad_cliente():
    if request.method == 'POST':
        nome = request.form['nome']
        cpf = request.form['cpf']
        telefone = request.form['telefone']
        insert_cliente(nome, cpf, telefone)
        return redirect('/')
    return render_template('cad_cliente.html')

@app.route('/cad_carro', methods=['GET', 'POST'])
def cad_carro():
    if request.method == 'POST':
        modelo = request.form['modelo']
        placa = request.form['placa']
        ano = request.form['ano']
        insert_carro(modelo, placa, ano)
        return redirect('/')
    return render_template('cad_carro.html')

@app.route('/cad_locacao', methods=['GET', 'POST'])
def cad_locacao():
    if request.method == 'POST':
        cpf_cliente = request.form['cliente_cpf']
        placa_carro = request.form['carro_placa']
        dias = request.form['dias']
        diaria = request.form['diaria']

        cliente_existe = clientes.find_one({'cpf': cpf_cliente})
        if not cliente_existe:
            flash('Erro: Cliente não encontrado.')
            return redirect('/cad_locacao')

        carro_disponivel = carros.find_one({'placa': placa_carro})
        if not carro_disponivel:
            flash('Erro: Carro não encontrado.')
            return redirect('/cad_locacao')
        elif not carro_disponivel['disponivel']:
            flash('Erro: Carro não está disponível.')
            return redirect('/cad_locacao')
        criar_locacao(cpf_cliente, placa_carro, int(dias), float(diaria))

        return redirect('/')
    
    return render_template('cad_locacao.html')

if __name__ == '__main__':
    app.run(debug=True)