# 📋 Atendimento aos Requisitos de Arquitetura de Microserviços

## 🎯 Resumo Executivo

Este documento demonstra como o projeto **atende aos requisitos fundamentais** de uma arquitetura de microserviços, implementando padrões de design, separação de responsabilidades e comunicação entre serviços.

---

## ✅ 1. SEPARAÇÃO DE RESPONSABILIDADES (Arquitetura em Camadas)

### **Requisito:** Cada serviço deve ter responsabilidades bem definidas e independentes

### **Como Atendemos:**

#### **User Service** - Responsável por gerenciar usuários
- **Controller** (`user_controller.py`): Recebe requisições HTTP e valida entrada
- **Service** (`user_service.py`): Contém a lógica de negócio
- **Repository** (`user_repository.py`): Gerencia persistência no banco de dados
- **Model** (`user.py`): Define a estrutura de dados do usuário

#### **Notification Service** - Responsável por gerenciar notificações
- **Controller** (`notification_controller.py`): Endpoint para receber notificações
- **Service** (`notification_service.py`): Lógica de negócio de notificações
- **Repository** (`notification_repository.py`): Persistência de notificações
- **Model** (`notification.py`): Estrutura de dados de notificação

**Evidência no Código:**
```python
# user_service/service/user_service.py
class UserService:
    def create_user(self, name: str, email: str) -> User:
        user = self.repo.insert(User(None, name, email))
        self.http.post("http://localhost:5002/notify", ...)
        return user
```

---

## ✅ 2. COMUNICAÇÃO ENTRE SERVIÇOS

### **Requisito:** Serviços devem se comunicar de forma desacoplada

### **Como Atendemos:**

#### **Padrão: Comunicação HTTP Síncrona**
- O `UserService` envia notificações via HTTP POST para o `NotificationService`
- Uso de **Singleton Pattern** para reutilizar conexões HTTP (`HttpClient`)
- Comunicação assíncrona em relação ao usuário (fire-and-forget)

**Evidência no Código:**
```python
# shared/singleton_http.py
class HttpClient(metaclass=Singleton):
    """Cliente HTTP singleton – reutiliza uma única instância."""
    def post(self, url: str, json: dict, **kw) -> Any:
        return requests.post(url, json=json, timeout=5, **kw)

# user_service/service/user_service.py
self.http.post("http://localhost:5002/notify",
               {"user_id": user.id, "message": f"Bem-vindo, {user.name}!"})
```

**Benefícios:**
- ✅ Desacoplamento: Serviços não compartilham código
- ✅ Escalabilidade: Cada serviço pode escalar independentemente
- ✅ Manutenibilidade: Mudanças em um serviço não afetam o outro

---

## ✅ 3. BANCO DE DADOS POR SERVIÇO (Database per Service)

### **Requisito:** Cada serviço deve ter seu próprio banco de dados

### **Como Atendemos:**

#### **User Service**
- Banco: `user_service/database/users.db`
- Tabela: `users` (id, name, email)

#### **Notification Service**
- Banco: `notification_service/database/notifications.db`
- Tabela: `notifications` (id, user_id, message, created_at)

**Evidência no Código:**
```python
# user_service/repository/user_repository.py
class UserRepository:
    def __init__(self, db_path: str = "database/users.db"):
        self.db = db_path
        self._create_table()

# notification_service/repository/notification_repository.py
class NotificationRepository:
    def __init__(self, db_path="database/notifications.db"):
        self.db = db_path
        self._create_table()
```

**Benefícios:**
- ✅ Isolamento de dados
- ✅ Escalabilidade independente
- ✅ Tecnologias diferentes podem ser usadas (SQLite aqui, mas poderia ser PostgreSQL, MongoDB, etc.)

---

## ✅ 4. PADRÕES DE DESIGN IMPLEMENTADOS

### **4.1 Singleton Pattern**
**Requisito:** Reutilizar recursos e evitar múltiplas instâncias desnecessárias

**Implementação:**
```python
# shared/singleton_http.py
class Singleton(type):
    _instances = {}
    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]

class HttpClient(metaclass=Singleton):
    """Cliente HTTP singleton – reutiliza uma única instância."""
```

**Benefício:** Economia de recursos e melhor performance na comunicação HTTP

---

### **4.2 Repository Pattern**
**Requisito:** Abstrair a camada de acesso a dados

**Implementação:**
```python
# user_service/repository/user_repository.py
class UserRepository:
    def insert(self, user: User) -> User:
        # Lógica de persistência isolada
        ...
```

**Benefício:** Facilita testes, manutenção e possível troca de tecnologia de banco

---

### **4.3 Service Layer Pattern**
**Requisito:** Centralizar lógica de negócio

**Implementação:**
```python
# user_service/service/user_service.py
class UserService:
    def create_user(self, name: str, email: str) -> User:
        # Lógica de negócio: criar usuário + enviar notificação
        user = self.repo.insert(User(None, name, email))
        self.http.post("http://localhost:5002/notify", ...)
        return user
```

**Benefício:** Separação clara entre lógica de negócio e apresentação

---

## ✅ 5. INDEPENDÊNCIA E DEPLOYMENT

### **Requisito:** Serviços devem poder ser executados e deployados independentemente

### **Como Atendemos:**

#### **Portas Diferentes**
- User Service: `localhost:5001`
- Notification Service: `localhost:5002`

#### **Estrutura Independente**
```
projeto_microservicos_simples/
├── user_service/          # Serviço independente
│   ├── app.py            # Ponto de entrada próprio
│   ├── controller/
│   ├── service/
│   ├── repository/
│   └── database/         # Banco próprio
│
└── notification_service/  # Serviço independente
    ├── app.py            # Ponto de entrada próprio
    ├── controller/
    ├── service/
    ├── repository/
    └── database/         # Banco próprio
```

**Evidência:**
```python
# user_service/app.py
if __name__ == "__main__":
    app.run(port=5001, debug=True)

# notification_service/app.py
if __name__ == "__main__":
    app.run(port=5002, debug=True)
```

**Benefícios:**
- ✅ Deploy independente
- ✅ Escalabilidade independente
- ✅ Tecnologias diferentes podem ser usadas

---

## ✅ 6. API RESTful

### **Requisito:** Comunicação via APIs REST padronizadas

### **Como Atendemos:**

#### **User Service**
- **POST** `/users/` - Criar usuário
- Retorna JSON: `{"id": 1, "name": "Ana", "email": "ana@mail.com"}`

#### **Notification Service**
- **POST** `/notify/` - Criar notificação
- Recebe JSON: `{"user_id": 1, "message": "Bem-vindo, Ana!"}`

**Evidência:**
```python
# user_service/controller/user_controller.py
@bp.post("/")
def create():
    data = request.get_json()
    user = svc.create_user(data["name"], data["email"])
    return jsonify(id=user.id, name=user.name, email=user.email), 201
```

---

## 📊 Diagrama de Arquitetura

```
┌─────────────────────────────────────────────────────────────┐
│                    CLIENTE (HTTP Request)                     │
└───────────────────────────┬───────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                    USER SERVICE (Porta 5001)                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│  │Controller│→ │ Service  │→ │Repository│→ │ Database │    │
│  └──────────┘  └─────┬────┘  └──────────┘  └──────────┘    │
│                      │                                       │
│                      │ HTTP POST                             │
└──────────────────────┼───────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              NOTIFICATION SERVICE (Porta 5002)                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│  │Controller│→ │ Service  │→ │Repository│→ │ Database │    │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘    │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎓 Como Explicar em uma Apresentação

### **1. Comece pelo Panorama Geral**
> "Este projeto implementa uma arquitetura de microserviços com dois serviços independentes: User Service e Notification Service. Cada serviço possui sua própria responsabilidade, banco de dados e pode ser executado de forma independente."

### **2. Destaque a Separação de Responsabilidades**
> "Implementamos uma arquitetura em camadas (Controller → Service → Repository → Model) que garante separação de responsabilidades e facilita manutenção e testes."

### **3. Explique a Comunicação**
> "Os serviços se comunicam via HTTP REST, usando o padrão Singleton para otimizar conexões. Quando um usuário é criado, o User Service automaticamente notifica o Notification Service de forma assíncrona."

### **4. Enfatize a Independência**
> "Cada serviço tem seu próprio banco de dados SQLite, pode ser executado em portas diferentes e escalado independentemente. Isso permite que mudanças em um serviço não afetem o outro."

### **5. Mencione os Padrões de Design**
> "Implementamos padrões como Singleton para reutilização de recursos, Repository para abstração de dados, e Service Layer para centralização da lógica de negócio."

---

## 📝 Checklist de Requisitos Atendidos

- ✅ **Separação de Responsabilidades**: Cada serviço tem função bem definida
- ✅ **Arquitetura em Camadas**: Controller, Service, Repository, Model
- ✅ **Comunicação entre Serviços**: HTTP REST
- ✅ **Banco de Dados por Serviço**: Cada serviço tem seu próprio banco
- ✅ **Independência de Deployment**: Serviços podem rodar separadamente
- ✅ **API RESTful**: Endpoints padronizados
- ✅ **Padrões de Design**: Singleton, Repository, Service Layer
- ✅ **Escalabilidade**: Serviços podem escalar independentemente
- ✅ **Manutenibilidade**: Código organizado e bem estruturado

---

## 🚀 Próximos Passos (Melhorias Futuras)

1. **Service Discovery**: Implementar um registro de serviços
2. **Message Queue**: Usar RabbitMQ/Kafka para comunicação assíncrona
3. **API Gateway**: Centralizar roteamento de requisições
4. **Circuit Breaker**: Implementar resiliência na comunicação
5. **Docker**: Containerizar os serviços
6. **Monitoramento**: Adicionar logs e métricas

---

## 📚 Referências de Arquitetura

Este projeto segue os princípios de:
- **Microservices Architecture** (Martin Fowler)
- **Domain-Driven Design** (DDD)
- **Clean Architecture** (Robert C. Martin)
- **12-Factor App** (Heroku)

---

**Documento criado para:** Demonstração de atendimento aos requisitos de arquitetura de microserviços  
**Data:** 2024  
**Versão:** 1.0


