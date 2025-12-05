# 🧪 Guia Prático de Testes - Microserviços

## 📋 Pré-requisitos

- Python 3.x instalado
- Ambiente virtual criado e ativado
- Dependências instaladas (`pip install -r requirements.txt`)

---

## 🚀 Passo 1: Iniciar os Serviços

### **Opção A: Dois Terminais (Recomendado)**

#### **Terminal 1 - User Service:**
```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
cd user_service
python app.py
```

**Saída esperada:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5001
```

#### **Terminal 2 - Notification Service:**
```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
cd notification_service
python app.py
```

**Saída esperada:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5002
```

---

## ✅ Passo 2: Verificar se os Serviços Estão Rodando

### **Verificar Portas:**
```powershell
netstat -ano | findstr ":5001 :5002"
```

**Saída esperada:**
```
TCP    127.0.0.1:5001         0.0.0.0:0              LISTENING
TCP    127.0.0.1:5002         0.0.0.0:0              LISTENING
```

### **Teste Rápido com PowerShell:**
```powershell
# Testar User Service
Invoke-WebRequest -Uri http://localhost:5001/users -Method GET -UseBasicParsing

# Testar Notification Service
Invoke-WebRequest -Uri http://localhost:5002/notify -Method GET -UseBasicParsing
```

---

## 🧪 Passo 3: Testes Práticos

### **Teste 1: Criar um Usuário**

#### **PowerShell:**
```powershell
$body = @{
    name = "João Silva"
    email = "joao@email.com"
} | ConvertTo-Json

$response = Invoke-WebRequest -Uri http://localhost:5001/users/ -Method POST -Body $body -ContentType "application/json" -UseBasicParsing
$response.Content
```

**Resposta esperada:**
```json
{
  "email": "joao@email.com",
  "id": 1,
  "name": "João Silva"
}
```

#### **cURL (se disponível):**
```bash
curl -X POST http://localhost:5001/users/ -H "Content-Type: application/json" -d "{\"name\":\"João Silva\",\"email\":\"joao@email.com\"}"
```

#### **Python (script de teste):**
```python
import requests

response = requests.post(
    "http://localhost:5001/users/",
    json={"name": "João Silva", "email": "joao@email.com"}
)
print(response.json())
```

---

### **Teste 2: Verificar Notificação Criada Automaticamente**

Quando você cria um usuário, o User Service automaticamente envia uma notificação para o Notification Service.

#### **Verificar no Banco de Dados:**
```powershell
# Instalar sqlite3 se necessário (geralmente já vem com Python)
python -c "import sqlite3; conn = sqlite3.connect('notification_service/database/notifications.db'); cursor = conn.cursor(); cursor.execute('SELECT * FROM notifications'); print(cursor.fetchall()); conn.close()"
```

#### **Ou usar Python para consultar:**
```python
import sqlite3

conn = sqlite3.connect('notification_service/database/notifications.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM notifications')
notifications = cursor.fetchall()
for n in notifications:
    print(f"ID: {n[0]}, User ID: {n[1]}, Message: {n[2]}, Created: {n[3]}")
conn.close()
```

---

### **Teste 3: Criar Múltiplos Usuários**

#### **Script PowerShell:**
```powershell
$users = @(
    @{name="Ana"; email="ana@email.com"},
    @{name="Bruno"; email="bruno@email.com"},
    @{name="Carla"; email="carla@email.com"}
)

foreach ($user in $users) {
    $body = $user | ConvertTo-Json
    $response = Invoke-WebRequest -Uri http://localhost:5001/users/ -Method POST -Body $body -ContentType "application/json" -UseBasicParsing
    Write-Host "Criado: $($response.Content)"
    Start-Sleep -Seconds 1
}
```

---

### **Teste 4: Verificar Comunicação entre Serviços**

#### **Criar usuário e verificar logs:**
1. Crie um usuário (Teste 1)
2. Observe os logs do **Notification Service** - você deve ver uma requisição POST recebida
3. Verifique o banco de notificações - deve ter uma entrada nova

---

## 📊 Passo 4: Testes de Validação

### **Teste de Validação 1: Email Duplicado**

```powershell
# Criar primeiro usuário
$body1 = '{"name":"Teste","email":"teste@email.com"}' | ConvertFrom-Json | ConvertTo-Json
Invoke-WebRequest -Uri http://localhost:5001/users/ -Method POST -Body $body1 -ContentType "application/json"

# Tentar criar com mesmo email (deve falhar)
$body2 = '{"name":"Outro","email":"teste@email.com"}' | ConvertFrom-Json | ConvertTo-Json
try {
    Invoke-WebRequest -Uri http://localhost:5001/users/ -Method POST -Body $body2 -ContentType "application/json"
} catch {
    Write-Host "Erro esperado: Email duplicado"
}
```

---

### **Teste de Validação 2: Dados Faltando**

```powershell
# Sem nome
$body = '{"email":"teste@email.com"}' | ConvertFrom-Json | ConvertTo-Json
try {
    Invoke-WebRequest -Uri http://localhost:5001/users/ -Method POST -Body $body -ContentType "application/json"
} catch {
    Write-Host "Erro esperado: Campo 'name' obrigatório"
}
```

---

## 🔍 Passo 5: Verificar Estrutura de Dados

### **Verificar Banco de Dados - User Service:**
```python
import sqlite3

conn = sqlite3.connect('user_service/database/users.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM users')
users = cursor.fetchall()
print("=== USUÁRIOS ===")
for u in users:
    print(f"ID: {u[0]}, Nome: {u[1]}, Email: {u[2]}")
conn.close()
```

### **Verificar Banco de Dados - Notification Service:**
```python
import sqlite3

conn = sqlite3.connect('notification_service/database/notifications.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM notifications')
notifications = cursor.fetchall()
print("=== NOTIFICAÇÕES ===")
for n in notifications:
    print(f"ID: {n[0]}, User ID: {n[1]}, Mensagem: {n[2]}, Criado: {n[3]}")
conn.close()
```

---

## 🎯 Passo 6: Teste Completo de Fluxo

### **Script Python Completo:**
```python
import requests
import time
import sqlite3

print("=== TESTE COMPLETO DE FLUXO ===\n")

# 1. Criar usuário
print("1. Criando usuário...")
response = requests.post(
    "http://localhost:5001/users/",
    json={"name": "Maria Santos", "email": "maria@email.com"}
)
user = response.json()
print(f"   ✓ Usuário criado: {user}\n")

# 2. Aguardar processamento
print("2. Aguardando processamento...")
time.sleep(2)

# 3. Verificar notificação criada
print("3. Verificando notificação...")
conn = sqlite3.connect('notification_service/database/notifications.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM notifications WHERE user_id = ?', (user['id'],))
notification = cursor.fetchone()
if notification:
    print(f"   ✓ Notificação encontrada:")
    print(f"     ID: {notification[0]}")
    print(f"     User ID: {notification[1]}")
    print(f"     Mensagem: {notification[2]}")
    print(f"     Criado em: {notification[3]}")
else:
    print("   ✗ Notificação não encontrada")
conn.close()

print("\n=== TESTE CONCLUÍDO ===")
```

**Salve como `teste_completo.py` e execute:**
```powershell
python teste_completo.py
```

---

## 🛠️ Passo 7: Testes com Postman/Insomnia

### **Configuração:**

1. **Criar Usuário:**
   - **Método:** POST
   - **URL:** `http://localhost:5001/users/`
   - **Headers:** `Content-Type: application/json`
   - **Body (JSON):**
   ```json
   {
     "name": "Pedro Costa",
     "email": "pedro@email.com"
   }
   ```

2. **Criar Notificação Diretamente:**
   - **Método:** POST
   - **URL:** `http://localhost:5002/notify/`
   - **Headers:** `Content-Type: application/json`
   - **Body (JSON):**
   ```json
   {
     "user_id": 1,
     "message": "Notificação de teste"
   }
   ```

---

## 📝 Passo 8: Script de Teste Automatizado

### **Criar arquivo `teste_automatico.py`:**

```python
import requests
import sqlite3
import time

def testar_microservicos():
    print("🧪 Iniciando testes automatizados...\n")
    
    # Teste 1: Criar usuário
    print("1️⃣ Testando criação de usuário...")
    try:
        response = requests.post(
            "http://localhost:5001/users/",
            json={"name": "Teste Automatizado", "email": "teste@automatico.com"},
            timeout=5
        )
        assert response.status_code == 201
        user = response.json()
        assert "id" in user
        assert "name" in user
        assert "email" in user
        print(f"   ✅ Usuário criado: ID {user['id']}")
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return False
    
    # Teste 2: Verificar notificação
    print("\n2️⃣ Verificando notificação automática...")
    time.sleep(1)
    try:
        conn = sqlite3.connect('notification_service/database/notifications.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM notifications WHERE user_id = ?', (user['id'],))
        notification = cursor.fetchone()
        conn.close()
        
        if notification:
            print(f"   ✅ Notificação encontrada: '{notification[2]}'")
        else:
            print("   ❌ Notificação não encontrada")
            return False
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return False
    
    # Teste 3: Verificar banco de usuários
    print("\n3️⃣ Verificando persistência no banco...")
    try:
        conn = sqlite3.connect('user_service/database/users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user['id'],))
        db_user = cursor.fetchone()
        conn.close()
        
        if db_user:
            print(f"   ✅ Usuário persistido: {db_user[1]} ({db_user[2]})")
        else:
            print("   ❌ Usuário não encontrado no banco")
            return False
    except Exception as e:
        print(f"   ❌ Erro: {e}")
        return False
    
    print("\n✅ Todos os testes passaram!")
    return True

if __name__ == "__main__":
    testar_microservicos()
```

**Executar:**
```powershell
python teste_automatico.py
```

---

## 🐛 Passo 9: Troubleshooting

### **Problema: Serviço não inicia**

**Solução:**
```powershell
# Verificar se a porta está em uso
netstat -ano | findstr ":5001"

# Se estiver, matar o processo
taskkill /PID <PID> /F

# Tentar novamente
python app.py
```

### **Problema: Erro de importação**

**Solução:**
```powershell
# Certificar que está no diretório correto
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples

# Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# Verificar instalação
pip list | findstr Flask
```

### **Problema: Banco de dados não encontrado**

**Solução:**
```powershell
# Criar diretórios manualmente
New-Item -ItemType Directory -Force -Path "user_service\database"
New-Item -ItemType Directory -Force -Path "notification_service\database"
```

---

## 📊 Checklist de Testes

- [ ] User Service inicia na porta 5001
- [ ] Notification Service inicia na porta 5002
- [ ] Criar usuário retorna JSON com id, name, email
- [ ] Notificação é criada automaticamente quando usuário é criado
- [ ] Dados são persistidos no banco de dados
- [ ] Email duplicado retorna erro
- [ ] Comunicação HTTP entre serviços funciona
- [ ] Ambos os serviços podem rodar simultaneamente

---

## 🎓 Dicas para Apresentação

1. **Demonstre ao vivo:**
   - Abra dois terminais
   - Inicie os serviços
   - Faça uma requisição de criação de usuário
   - Mostre a notificação criada automaticamente

2. **Mostre os logs:**
   - Logs do User Service mostrando a requisição recebida
   - Logs do Notification Service mostrando a notificação recebida

3. **Mostre os bancos de dados:**
   - Abra os arquivos `.db` ou consulte via Python
   - Demonstre que os dados estão isolados

---

## 🚀 Próximos Passos

Após validar os testes básicos, você pode:

1. Adicionar mais endpoints (GET, PUT, DELETE)
2. Implementar tratamento de erros
3. Adicionar validações mais robustas
4. Implementar testes unitários
5. Adicionar logging estruturado

---

**Boa sorte com os testes! 🎉**


