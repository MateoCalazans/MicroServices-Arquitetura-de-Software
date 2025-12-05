# Script de Teste Rápido - Microserviços
# Uso: .\teste_rapido.ps1

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  TESTE RÁPIDO - MICROSERVIÇOS" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Verificar se os serviços estão rodando
Write-Host "1. Verificando serviços..." -ForegroundColor Yellow
$ports = netstat -ano | findstr ":5001 :5002"
if ($ports) {
    Write-Host "   ✓ Serviços estão rodando" -ForegroundColor Green
} else {
    Write-Host "   ✗ Serviços não estão rodando!" -ForegroundColor Red
    Write-Host "   Inicie os serviços primeiro:" -ForegroundColor Yellow
    Write-Host "   Terminal 1: cd user_service && python app.py" -ForegroundColor Yellow
    Write-Host "   Terminal 2: cd notification_service && python app.py" -ForegroundColor Yellow
    exit
}

# Teste 1: Criar usuário
Write-Host "`n2. Criando usuário..." -ForegroundColor Yellow
$timestamp = Get-Date -Format "yyyyMMddHHmmss"
$body = @{
    name = "Teste PowerShell"
    email = "teste$timestamp@email.com"
} | ConvertTo-Json

try {
    $response = Invoke-WebRequest -Uri "http://localhost:5001/users/" -Method POST -Body $body -ContentType "application/json" -UseBasicParsing
    $user = $response.Content | ConvertFrom-Json
    Write-Host "   ✓ Usuário criado com sucesso!" -ForegroundColor Green
    Write-Host "      ID: $($user.id)" -ForegroundColor White
    Write-Host "      Nome: $($user.name)" -ForegroundColor White
    Write-Host "      Email: $($user.email)" -ForegroundColor White
    $userId = $user.id
} catch {
    Write-Host "   ✗ Erro ao criar usuário: $_" -ForegroundColor Red
    exit
}

# Teste 2: Verificar notificação
Write-Host "`n3. Verificando notificação..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

try {
    python -c "import sqlite3; conn = sqlite3.connect('notification_service/database/notifications.db'); cursor = conn.cursor(); cursor.execute('SELECT * FROM notifications WHERE user_id = ?', ($userId,)); n = cursor.fetchone(); conn.close(); print('Notificação encontrada!' if n else 'Notificação não encontrada'); print(f'   Mensagem: {n[2]}' if n else '')"
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   ✓ Notificação verificada" -ForegroundColor Green
    } else {
        Write-Host "   ✗ Erro ao verificar notificação" -ForegroundColor Red
    }
} catch {
    Write-Host "   ⚠ Não foi possível verificar notificação automaticamente" -ForegroundColor Yellow
    Write-Host "   Verifique manualmente em: notification_service/database/notifications.db" -ForegroundColor Yellow
}

# Teste 3: Criar mais usuários
Write-Host "`n4. Criando múltiplos usuários..." -ForegroundColor Yellow
$users = @(
    @{name="Alice"; email="alice$timestamp@email.com"},
    @{name="Bob"; email="bob$timestamp@email.com"}
)

$created = 0
foreach ($u in $users) {
    try {
        $body = $u | ConvertTo-Json
        $response = Invoke-WebRequest -Uri "http://localhost:5001/users/" -Method POST -Body $body -ContentType "application/json" -UseBasicParsing
        Write-Host "   ✓ $($u.name) criado" -ForegroundColor Green
        $created++
        Start-Sleep -Milliseconds 500
    } catch {
        Write-Host "   ✗ Erro ao criar $($u.name)" -ForegroundColor Red
    }
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  TESTE CONCLUÍDO" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "Para verificar os dados:" -ForegroundColor Yellow
Write-Host "  python -c `"import sqlite3; conn = sqlite3.connect('user_service/database/users.db'); print(conn.execute('SELECT * FROM users').fetchall()); conn.close()`"" -ForegroundColor White
Write-Host "  python -c `"import sqlite3; conn = sqlite3.connect('notification_service/database/notifications.db'); print(conn.execute('SELECT * FROM notifications').fetchall()); conn.close()`"" -ForegroundColor White


