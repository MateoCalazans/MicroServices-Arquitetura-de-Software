# Projeto Microserviços – Mínimo & Funcional

## Dependências
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

## Rode os dois serviços
# Terminal 1
cd user_service && python app.py
# Terminal 2
cd notification_service && python app.py

## Teste
curl -X POST localhost:5001/users -H "Content-Type: application/json" \
     -d '{"name":"Ana","email":"ana@mail.com"}'
# Resposta: {"id":1,"name":"Ana","email":"ana@mail.com"}

sqlite3 notification_service/database/notifications.db \
        "SELECT * FROM notifications;"