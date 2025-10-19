from db import db   

# Define a classe Carro, que representa a tabela 'carros' no banco de dados
class Carro(db.Model):
    # Define o nome da tabela no banco de dados
    __tablename__ = 'carros'

    # Define a coluna 'id' como chave primaria, do tipo inteiro e auto-incrementável
    id = db.Column(db.Integer, primary_key=True)

    # Define a coluna 'modelo', do tipo strinf com até 80 caracteres, não pode ser nula
    modelo = db.Column(db.string(80), nullable=False)

    # Define a coluna 'marca', do tipo string com até  80 caracteres, não pode ser nula
    marca = db.Column(db.string(80), nullble=False)

    # Define a coluna 'ano', tipo inteiro, não pode ser nula
    ano = db.Column(db.Integer, nullable=False)

    def json(self):
        """
        Metodo que retorna os dados do caro em formato JSON
        
        Retorno:
             dict: Dicionario contendo os atributos do carro
        """
        return {
            'id': self.id,
            'modelo': self.modelo,
            'marca': self.marca,
            'ano': self.ano
        }