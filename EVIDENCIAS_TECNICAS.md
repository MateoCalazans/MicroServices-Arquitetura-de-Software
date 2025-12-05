# 🔍 Evidências Técnicas - Atendimento aos Requisitos

## 📁 Estrutura do Projeto

```
projeto_microservicos_simples/
│
├── user_service/                    ← SERVIÇO 1: Independente
│   ├── app.py                      ← Ponto de entrada próprio
│   ├── controller/
│   │   └── user_controller.py      ← Recebe requisições HTTP
│   ├── service/
│   │   └── user_service.py         ← Lógica de negócio
│   ├── repository/
│   │   └── user_repository.py      ← Acesso a dados
│   ├── model/
│   │   └── user.py                 ← Estrutura de dados
│   └── database/
│       └── users.db                 ← BANCO PRÓPRIO
│
├── notification_service/            ← SERVIÇO 2: Independente
│   ├── app.py                      ← Ponto de entrada próprio
│   ├── controller/
│   │   └── notification_controller.py
│   ├── service/
│   │   └── notification_service.py
│   ├── repository/
│   │   └── notification_repository.py
│   ├── model/
│   │   └── notification.py
│   └── database/
│       └── notifications.db         ← BANCO PRÓPRIO
│
└── shared/                          ← Código compartilhado (opcional)
    └── singleton_http.py            ← HttpClient Singleton
```

---

## ✅ EVIDÊNCIA 1: Separação de Responsabilidades

### Arquitetura em Camadas - User Service

```python
# CAMADA 1: Controller (Apresentação)
# user_service/controller/user_controller.py
from flask import Blueprint, request, jsonify
from service.user_service import UserService

bp = Blueprint("users", __name__, url_prefix="/users")
svc = UserService()

@bp.post("/")
def create():
    data = request.get_json()
    user = svc.create_user(data["name"], data["email"])
    return jsonify(id=user.id, name=user.name, email=user.email), 201
```

```python
# CAMADA 2: Service (Lógica de Negócio)
# user_service/service/user_service.py
from repository.user_repository import UserRepository
from model.user import User
from shared.singleton_http import HttpClient

class UserService:
    def __init__(self):
        self.repo = UserRepository()      # Acesso a dados
        self.http = HttpClient()          # Comunicação HTTP

    def create_user(self, name: str, email: str) -> User:
        # 1. Persiste o usuário
        user = self.repo.insert(User(None, name, email))
        
        # 2. Notifica outro serviço (comunicação entre serviços)
        self.http.post("http://localhost:5002/notify",
                       {"user_id": user.id, "message": f"Bem-vindo, {user.name}!"})
        
        return user
```

```python
# CAMADA 3: Repository (Acesso a Dados)
# user_service/repository/user_repository.py
import sqlite3
from contextlib import closing
from model.user import User

class UserRepository:
    def __init__(self, db_path: str = "database/users.db"):
        self.db = db_path  # Banco próprio do serviço
        self._create_table()

    def insert(self, user: User) -> User:
        with closing(sqlite3.connect(self.db)) as conn:
            cur = conn.execute("INSERT INTO users(name,email) VALUES (?,?)",
                               (user.name, user.email))
            conn.commit()
            user.id = cur.lastrowid
            return user
```

```python
# CAMADA 4: Model (Estrutura de Dados)
# user_service/model/user.py
from dataclasses import dataclass

@dataclass
class User:
    id: int | None
    name: str
    email: str
```

**✅ CONCLUSÃO:** Separação clara em 4 camadas, cada uma com responsabilidade única.

---

## ✅ EVIDÊNCIA 2: Comunicação entre Serviços

### Padrão Singleton para HttpClient

```python
# shared/singleton_http.py
import requests
from typing import Any

class Singleton(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]

class HttpClient(metaclass=Singleton):
    """Cliente HTTP singleton – reutiliza uma única instância."""
    def post(self, url: str, json: dict, **kw) -> Any:
        return requests.post(url, json=json, timeout=5, **kw)
```

### Comunicação HTTP REST

```python
# user_service/service/user_service.py
# Quando cria um usuário, notifica o Notification Service
self.http.post("http://localhost:5002/notify",
               {"user_id": user.id, "message": f"Bem-vindo, {user.name}!"})
```

### Endpoint que recebe a comunicação

```python
# notification_service/controller/notification_controller.py
from flask import Blueprint, request, jsonify
from service.notification_service import NotificationService

bp = Blueprint("notify", __name__, url_prefix="/notify")
svc = NotificationService()

@bp.post("/")
def create():
    data = request.get_json()
    n = svc.notify(data["user_id"], data["message"])
    return jsonify(id=n.id, user_id=n.user_id, message=n.message,
                   created_at=n.created_at), 201
```

**✅ CONCLUSÃO:** Comunicação desacoplada via HTTP REST, usando padrão Singleton para otimização.

---

## ✅ EVIDÊNCIA 3: Banco de Dados por Serviço

### User Service - Banco Próprio

```python
# user_service/repository/user_repository.py
class UserRepository:
    def __init__(self, db_path: str = "database/users.db"):
        self.db = db_path  # ← Banco isolado do User Service
        self._create_table()

    def _create_table(self):
        with closing(sqlite3.connect(self.db)) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS users(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT NOT NULL,
                                email TEXT UNIQUE NOT NULL);""")
            conn.commit()
```

### Notification Service - Banco Próprio

```python
# notification_service/repository/notification_repository.py
class NotificationRepository:
    def __init__(self, db_path="database/notifications.db"):
        self.db = db_path  # ← Banco isolado do Notification Service
        self._create_table()

    def _create_table(self):
        with closing(sqlite3.connect(self.db)) as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS notifications(
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                user_id INTEGER NOT NULL,
                                message TEXT NOT NULL,
                                created_at TEXT NOT NULL);""")
            conn.commit()
```

**✅ CONCLUSÃO:** Cada serviço tem seu próprio banco de dados, garantindo isolamento completo.

---

## ✅ EVIDÊNCIA 4: Independência de Deployment

### User Service - App Independente

```python
# user_service/app.py
import sys
from pathlib import Path

root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

from flask import Flask
from controller.user_controller import bp as user_bp

app = Flask(__name__)
app.register_blueprint(user_bp)

if __name__ == "__main__":
    app.run(port=5001, debug=True)  # ← Porta própria
```

### Notification Service - App Independente

```python
# notification_service/app.py
import sys
from pathlib import Path

root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

from flask import Flask
from controller.notification_controller import bp as notify_bp

app = Flask(__name__)
app.register_blueprint(notify_bp)

if __name__ == "__main__":
    app.run(port=5002, debug=True)  # ← Porta própria
```

**✅ CONCLUSÃO:** Cada serviço pode ser executado e deployado independentemente em portas diferentes.

---

## ✅ EVIDÊNCIA 5: Fluxo Completo de Funcionamento

### 1. Cliente faz requisição

```bash
POST http://localhost:5001/users/
Content-Type: application/json

{
  "name": "Ana",
  "email": "ana@mail.com"
}
```

### 2. User Service processa

```
Cliente → Controller → Service → Repository → Database
                              ↓
                         HTTP POST
                              ↓
                    Notification Service
```

### 3. Notification Service recebe

```
HTTP POST → Controller → Service → Repository → Database
```

### 4. Resposta ao cliente

```json
{
  "id": 1,
  "name": "Ana",
  "email": "ana@mail.com"
}
```

**✅ CONCLUSÃO:** Fluxo completo demonstrando comunicação entre serviços.

---

## 📊 Comparação: Monolito vs Microserviços

### ❌ Arquitetura Monolítica (NÃO é o caso)

```
┌─────────────────────────────┐
│      Aplicação Única         │
│  ┌───────────────────────┐  │
│  │  User + Notification  │  │
│  │  Banco Compartilhado  │  │
│  └───────────────────────┘  │
└─────────────────────────────┘
```

### ✅ Arquitetura de Microserviços (NOSSO CASO)

```
┌─────────────────┐         ┌─────────────────┐
│  User Service   │  HTTP   │Notification Svc │
│  Porta 5001     │────────▶│  Porta 5002     │
│  Banco Próprio  │         │  Banco Próprio  │
└─────────────────┘         └─────────────────┘
```

---

## 🎯 Resumo das Evidências

| Aspecto | Evidência | Arquivo |
|---------|-----------|---------|
| **Separação de Camadas** | Controller/Service/Repository/Model | `user_service/controller/`, `service/`, etc. |
| **Comunicação HTTP** | POST entre serviços | `user_service/service/user_service.py:12` |
| **Singleton Pattern** | HttpClient reutilizado | `shared/singleton_http.py` |
| **Banco por Serviço** | 2 bancos SQLite separados | `user_service/database/`, `notification_service/database/` |
| **Independência** | Apps e portas separadas | `user_service/app.py:15`, `notification_service/app.py:15` |
| **API RESTful** | Endpoints POST padronizados | `user_controller.py:7`, `notification_controller.py:7` |

---

## 💬 Frases para Usar na Apresentação

1. **"Como vocês podem ver na estrutura de pastas..."**
   - Mostre a organização em camadas

2. **"Aqui está a evidência de comunicação entre serviços..."**
   - Mostre o código do `user_service.py` linha 12

3. **"Cada serviço tem seu próprio banco de dados..."**
   - Mostre os arquivos `.db` em pastas separadas

4. **"Implementei o padrão Singleton para otimizar conexões..."**
   - Mostre `singleton_http.py`

5. **"Os serviços podem rodar independentemente..."**
   - Execute os dois serviços em terminais diferentes

---

## ✅ Conclusão Final

**TODAS as evidências técnicas demonstram que o projeto atende aos requisitos de arquitetura de microserviços:**

1. ✅ Separação clara de responsabilidades
2. ✅ Comunicação desacoplada via HTTP
3. ✅ Banco de dados isolado por serviço
4. ✅ Arquitetura em camadas bem definida
5. ✅ Independência de deployment
6. ✅ Padrões de design implementados

**O código é a prova de que compreendi e implementei corretamente os conceitos de microserviços.**


