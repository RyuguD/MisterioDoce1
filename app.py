from flask import Flask
from dotenv import load_dotenv
import os
from routes.public_route import public_bp
from routes.admin_route import admin_bp
from routes.cart_route import cart_bp  
from routes.payment_route import payment_bp 

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

# Configurar a aplicação Flask
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY') 

# Registrar os blueprints com prefixo
app.register_blueprint(public_bp) 
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(cart_bp, url_prefix='/cart')  
app.register_blueprint(payment_bp, url_prefix='/payment')
# app.register_blueprint()

# Executar a aplicação
if __name__ == '__main__':
    app.run(debug=True)

