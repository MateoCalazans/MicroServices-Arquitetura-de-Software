#!/bin/bash

echo "🧪 Testando os microserviços..."
echo ""

# Testar criação de usuário
echo "1. Criando usuário Ana..."
curl -X POST localhost:5001/users -H "Content-Type: application/json" \
     -d '{"name":"Ana","email":"ana@mail.com"}'
echo ""
echo ""

# Testar criação de outro usuário
echo "2. Criando usuário Bruno..."
curl -X POST localhost:5001/users -H "Content-Type: application/json" \
     -d '{"name":"Bruno","email":"bruno@mail.com"}'
echo ""
echo ""

# Verificar notificações
echo "3. Verificando notificações criadas..."
echo "Notificações no banco de dados:"
sqlite3 notification_service/database/notifications.db "SELECT * FROM notifications;"
echo ""

echo "✅ Teste concluído!"