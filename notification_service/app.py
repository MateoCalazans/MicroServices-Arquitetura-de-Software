import sys
from pathlib import Path

# Adiciona o diretório raiz ao path para importar o módulo shared
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

from flask import Flask
from controller.notification_controller import bp as notify_bp

app = Flask(__name__)

# Configurar CORS para permitir requisições do navegador
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

app.register_blueprint(notify_bp)

if __name__ == "__main__":
    app.run(port=5002, debug=True)