from flask import Flask
from db import db
from Routes.carro_routes import carro_routes

# Inicializa a aplicação Flask
app = Flask(__name__)

# Configuração do banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///carros.db' # Caminho do bando de dados
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializa a conexão com o banco de dados
db.init_app(app)

# Registra as rotas do Blueprint de carros
app.register_blueprint(carro_routes)

# Verifica se o script esta sendo executado diretamente
if __name__ == '__main__':
    # Garante que as tabelas do banco de dados seraõ criadas antes de rodas a aplicação
    with app.app_context():
        db.create_all()
    # Inicia o servidor Flask no modo debug
    app.run(debug=True)
