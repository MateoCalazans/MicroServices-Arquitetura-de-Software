#!/bin/bash

echo "🚀 Configurando ambiente de microserviços..."

# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

echo "✅ Ambiente configurado com sucesso!"
echo ""
echo "📋 Para executar os serviços:"
echo "  Terminal 1: cd user_service && python app.py"
echo "  Terminal 2: cd notification_service && python app.py"
echo ""
echo "🧪 Para testar:"
echo "  curl -X POST localhost:5001/users -H \"Content-Type: application/json\" \\"
echo "       -d '{\"name\":\"Ana\",\"email\":\"ana@mail.com\"}'"