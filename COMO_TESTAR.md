# 🧪 Como Testar na Prática - Guia Rápido

## ⚡ Teste Rápido (2 minutos)

### **1. Iniciar os Serviços**

Abra **2 terminais** e execute:

**Terminal 1:**
```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
cd user_service
python app.py
```

**Terminal 2:**
```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
cd notification_service
python app.py
```

### **2. Executar Teste Automatizado**

Em um **3º terminal**, execute:

```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
python teste_completo.py
```

**Ou use o script PowerShell:**
```powershell
.\teste_rapido.ps1
```

---

## 🎯 Teste Manual Rápido

### **Criar um Usuário:**

```powershell
$body = '{"name":"João","email":"joao@email.com"}' | ConvertFrom-Json | ConvertTo-Json
Invoke-WebRequest -Uri http://localhost:5001/users/ -Method POST -Body $body -ContentType "application/json" -UseBasicParsing
```

**Resposta esperada:**
```json
{
  "id": 1,
  "name": "João",
  "email": "joao@email.com"
}
```

### **Verificar Notificação Criada:**

```powershell
python -c "import sqlite3; conn = sqlite3.connect('notification_service/database/notifications.db'); print(conn.execute('SELECT * FROM notifications').fetchall()); conn.close()"
```

---

## 📋 Checklist de Testes

Execute estes testes na ordem:

- [ ] ✅ Serviços iniciados (portas 5001 e 5002)
- [ ] ✅ Criar usuário retorna JSON válido
- [ ] ✅ Notificação é criada automaticamente
- [ ] ✅ Dados persistem no banco
- [ ] ✅ Email duplicado é rejeitado
- [ ] ✅ Múltiplos usuários podem ser criados

---

## 🚀 Testes Avançados

Veja o arquivo `GUIA_TESTES_PRATICOS.md` para:
- Testes detalhados
- Scripts Python completos
- Troubleshooting
- Testes com Postman

---

## 💡 Dica Rápida

**Para testar tudo de uma vez:**
```powershell
# Terminal 1 e 2: Inicie os serviços
# Terminal 3: Execute
python teste_completo.py
```

Isso vai executar todos os testes automaticamente e mostrar um relatório completo!


