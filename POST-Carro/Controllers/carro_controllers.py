from Models.carro_models import Carro
from db import db
import json
from flask import make_response

def create_carro(carro_data):
    # Cria uma nova instacia da classe Carro com os dados fornecidos
    novo_carro = Carro(
        modelo=carro_data['modelo'],
        marca=carro_data['marca'],
        ano=carro_data['ano']
    )

    # Adicionar o novo carro á sessão do banco de dados
    db.session.add(novo_carro)
    # Comfirma a transação para salvar o novo carro no banco de dados
    db.session.commit()

    # Cria uma resposta HTTP personalizada no formato JSON
    response = make_response(
        json.dumps({
            'mensagem': 'Carro cadastrado com sucesso!', # Mensgaem de suceso
            'carro': novo_carro.json()  # Dados do carro recém-criado
        }, sort_keys=False) # Mantem a ordem dos campos no JSON
    )

    # Define o cabecalho da resposta como JSON
    response.headers['Content-Type'] = 'application/json'

    # Retorna a resposta para o cliente
    return response