#!/usr/bin/env python3
"""
Script de Teste Completo para Microserviços
Testa criação de usuário, comunicação entre serviços e persistência
"""

import requests
import sqlite3
import time
import sys
from pathlib import Path

# Cores para output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_success(msg):
    print(f"{Colors.GREEN}✓ {msg}{Colors.RESET}")

def print_error(msg):
    print(f"{Colors.RED}✗ {msg}{Colors.RESET}")

def print_info(msg):
    print(f"{Colors.BLUE}ℹ {msg}{Colors.RESET}")

def print_header(msg):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{msg}{Colors.RESET}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.RESET}\n")

def test_service_availability():
    """Testa se os serviços estão rodando"""
    print_header("TESTE 1: Disponibilidade dos Serviços")
    
    services = [
        ("User Service", "http://localhost:5001/users/"),
        ("Notification Service", "http://localhost:5002/notify/")
    ]
    
    all_available = True
    for name, url in services:
        try:
            response = requests.get(url, timeout=2)
            print_success(f"{name} está respondendo (Status: {response.status_code})")
        except requests.exceptions.ConnectionError:
            print_error(f"{name} não está rodando em {url}")
            all_available = False
        except Exception as e:
            print_error(f"Erro ao conectar com {name}: {e}")
            all_available = False
    
    return all_available

def test_create_user():
    """Testa criação de usuário"""
    print_header("TESTE 2: Criação de Usuário")
    
    user_data = {
        "name": "Teste Automatizado",
        "email": f"teste_{int(time.time())}@email.com"
    }
    
    try:
        print_info(f"Criando usuário: {user_data['name']} ({user_data['email']})")
        response = requests.post(
            "http://localhost:5001/users/",
            json=user_data,
            timeout=5
        )
        
        if response.status_code == 201:
            user = response.json()
            print_success(f"Usuário criado com sucesso!")
            print(f"   ID: {user['id']}")
            print(f"   Nome: {user['name']}")
            print(f"   Email: {user['email']}")
            return user
        else:
            print_error(f"Erro ao criar usuário. Status: {response.status_code}")
            print(f"   Resposta: {response.text}")
            return None
            
    except Exception as e:
        print_error(f"Erro na requisição: {e}")
        return None

def test_notification_created(user_id):
    """Verifica se notificação foi criada automaticamente"""
    print_header("TESTE 3: Verificação de Notificação Automática")
    
    print_info("Aguardando processamento...")
    time.sleep(2)
    
    db_path = Path("notification_service/database/notifications.db")
    
    if not db_path.exists():
        print_error(f"Banco de dados não encontrado: {db_path}")
        return False
    
    try:
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM notifications WHERE user_id = ? ORDER BY id DESC LIMIT 1',
            (user_id,)
        )
        notification = cursor.fetchone()
        conn.close()
        
        if notification:
            print_success("Notificação encontrada!")
            print(f"   ID: {notification[0]}")
            print(f"   User ID: {notification[1]}")
            print(f"   Mensagem: {notification[2]}")
            print(f"   Criado em: {notification[3]}")
            return True
        else:
            print_error(f"Nenhuma notificação encontrada para user_id {user_id}")
            return False
            
    except Exception as e:
        print_error(f"Erro ao consultar banco: {e}")
        return False

def test_user_persistence(user_id):
    """Verifica se usuário foi persistido no banco"""
    print_header("TESTE 4: Persistência no Banco de Dados")
    
    db_path = Path("user_service/database/users.db")
    
    if not db_path.exists():
        print_error(f"Banco de dados não encontrado: {db_path}")
        return False
    
    try:
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            print_success("Usuário encontrado no banco!")
            print(f"   ID: {user[0]}")
            print(f"   Nome: {user[1]}")
            print(f"   Email: {user[2]}")
            return True
        else:
            print_error(f"Usuário não encontrado no banco (ID: {user_id})")
            return False
            
    except Exception as e:
        print_error(f"Erro ao consultar banco: {e}")
        return False

def test_duplicate_email():
    """Testa validação de email duplicado"""
    print_header("TESTE 5: Validação de Email Duplicado")
    
    email = f"duplicado_{int(time.time())}@email.com"
    
    # Criar primeiro usuário
    try:
        response1 = requests.post(
            "http://localhost:5001/users/",
            json={"name": "Primeiro", "email": email},
            timeout=5
        )
        if response1.status_code == 201:
            print_success(f"Primeiro usuário criado com email: {email}")
        else:
            print_error("Erro ao criar primeiro usuário")
            return False
    except Exception as e:
        print_error(f"Erro: {e}")
        return False
    
    # Tentar criar segundo usuário com mesmo email
    time.sleep(1)
    try:
        response2 = requests.post(
            "http://localhost:5001/users/",
            json={"name": "Segundo", "email": email},
            timeout=5
        )
        if response2.status_code != 201:
            print_success("Email duplicado rejeitado corretamente")
            return True
        else:
            print_error("Email duplicado foi aceito (não deveria)")
            return False
    except Exception as e:
        print_error(f"Erro: {e}")
        return False

def test_multiple_users():
    """Testa criação de múltiplos usuários"""
    print_header("TESTE 6: Criação de Múltiplos Usuários")
    
    users = [
        {"name": "Alice", "email": f"alice_{int(time.time())}@email.com"},
        {"name": "Bob", "email": f"bob_{int(time.time())}@email.com"},
        {"name": "Charlie", "email": f"charlie_{int(time.time())}@email.com"}
    ]
    
    created = 0
    for user_data in users:
        try:
            response = requests.post(
                "http://localhost:5001/users/",
                json=user_data,
                timeout=5
            )
            if response.status_code == 201:
                created += 1
                print_success(f"Usuário criado: {user_data['name']}")
            time.sleep(0.5)
        except Exception as e:
            print_error(f"Erro ao criar {user_data['name']}: {e}")
    
    print_info(f"Total de usuários criados: {created}/{len(users)}")
    return created == len(users)

def show_statistics():
    """Mostra estatísticas dos bancos de dados"""
    print_header("ESTATÍSTICAS")
    
    # Estatísticas de usuários
    try:
        conn = sqlite3.connect("user_service/database/users.db")
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM users')
        user_count = cursor.fetchone()[0]
        conn.close()
        print_info(f"Total de usuários no banco: {user_count}")
    except Exception as e:
        print_error(f"Erro ao consultar usuários: {e}")
    
    # Estatísticas de notificações
    try:
        conn = sqlite3.connect("notification_service/database/notifications.db")
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM notifications')
        notif_count = cursor.fetchone()[0]
        conn.close()
        print_info(f"Total de notificações no banco: {notif_count}")
    except Exception as e:
        print_error(f"Erro ao consultar notificações: {e}")

def main():
    """Função principal"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║     TESTE AUTOMATIZADO - PROJETO MICROSERVIÇOS           ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print(Colors.RESET)
    
    results = []
    
    # Teste 1: Disponibilidade
    if not test_service_availability():
        print_error("\n⚠️  Serviços não estão rodando. Inicie-os primeiro!")
        print_info("Terminal 1: cd user_service && python app.py")
        print_info("Terminal 2: cd notification_service && python app.py")
        sys.exit(1)
    
    # Teste 2: Criar usuário
    user = test_create_user()
    if not user:
        print_error("\n❌ Falha ao criar usuário. Testes interrompidos.")
        sys.exit(1)
    
    results.append(("Criação de Usuário", True))
    
    # Teste 3: Verificar notificação
    notif_ok = test_notification_created(user['id'])
    results.append(("Notificação Automática", notif_ok))
    
    # Teste 4: Verificar persistência
    persist_ok = test_user_persistence(user['id'])
    results.append(("Persistência no Banco", persist_ok))
    
    # Teste 5: Email duplicado
    duplicate_ok = test_duplicate_email()
    results.append(("Validação Email Duplicado", duplicate_ok))
    
    # Teste 6: Múltiplos usuários
    multiple_ok = test_multiple_users()
    results.append(("Múltiplos Usuários", multiple_ok))
    
    # Estatísticas
    show_statistics()
    
    # Resumo final
    print_header("RESUMO DOS TESTES")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        if result:
            print_success(f"{test_name}")
        else:
            print_error(f"{test_name}")
    
    print(f"\n{Colors.BOLD}Resultado: {passed}/{total} testes passaram{Colors.RESET}")
    
    if passed == total:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 Todos os testes passaram!{Colors.RESET}\n")
        return 0
    else:
        print(f"\n{Colors.YELLOW}{Colors.BOLD}⚠️  Alguns testes falharam{Colors.RESET}\n")
        return 1

if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Teste interrompido pelo usuário{Colors.RESET}")
        sys.exit(1)
    except Exception as e:
        print_error(f"Erro inesperado: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


