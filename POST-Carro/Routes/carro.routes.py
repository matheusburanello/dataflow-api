from flask import Blueprint, request
from Controllers.carro_controllers import create_carro

# Cria um Blueprint chamado 'carro__routes', que agrupa as rotas relacionadas
carro_routes = Blueprint('carro_routes', __name__)

# Define a rota '/Carro' que aceita requisições HTTP do tipo POST
@carro_routes.route('/Carro', methods=['POST'])

# Cadastra um novo carro a partir dos dados recebidos em JSON
def carros_post():

    #Obtem os dados enviados no corpo da requisiçãp em formato JSON
    carro_data = request.json

    # Chama a função 'create_carro' para processar os dados e salvar no banco de dados
    return create_carro(carro_data)