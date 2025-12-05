# 🎨 Como Usar a Interface de Testes

## 🚀 Passo a Passo

### **1. Iniciar os Serviços**

Abra **2 terminais** e execute:

**Terminal 1 - User Service:**
```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
cd user_service
python app.py
```

**Terminal 2 - Notification Service:**
```powershell
cd C:\Users\Mateo\Downloads\projeto_microservicos_simples
.\venv\Scripts\Activate.ps1
cd notification_service
python app.py
```

### **2. Abrir a Interface**

1. Abra o arquivo `interface_testes.html` no seu navegador
   - **Método 1:** Clique duas vezes no arquivo
   - **Método 2:** Arraste o arquivo para o navegador
   - **Método 3:** Clique com botão direito → "Abrir com" → Navegador

2. A interface será aberta e mostrará:
   - ✅ Status dos serviços (verde = online, vermelho = offline)
   - 📝 Formulários para criar usuários e notificações
   - 📊 Área de resultados e logs

### **3. Testar os Serviços**

#### **Criar um Usuário:**
1. Preencha o campo "Nome" (ex: João Silva)
2. Preencha o campo "Email" (ex: joao@email.com)
3. Clique em "Criar Usuário"
4. Veja a resposta na área de resultados

#### **Criar uma Notificação:**
1. Preencha o "User ID" (ex: 1)
2. Preencha a "Mensagem" (ex: Notificação de teste)
3. Clique em "Criar Notificação"
4. Veja a resposta na área de resultados

### **4. Observar os Resultados**

- ✅ **Sucesso:** Respostas em verde com os dados retornados
- ❌ **Erro:** Mensagens de erro em vermelho
- 📝 **Logs:** Todas as ações são registradas no log

---

## 🎯 Funcionalidades da Interface

### **Status em Tempo Real**
- Indicadores visuais mostram se os serviços estão online/offline
- Atualização automática a cada 5 segundos

### **Testes Interativos**
- Formulários intuitivos para criar usuários e notificações
- Respostas formatadas em JSON
- Feedback visual imediato

### **Log de Ações**
- Registro de todas as ações realizadas
- Timestamp de cada ação
- Cores diferentes para sucesso/erro/info

---

## 💡 Dicas

1. **Verifique o Status:** Antes de testar, certifique-se de que ambos os serviços estão online (indicadores verdes)

2. **Teste o Fluxo Completo:**
   - Crie um usuário primeiro
   - Use o ID retornado para criar uma notificação
   - Observe que a notificação é criada automaticamente quando você cria um usuário

3. **Erros Comuns:**
   - Se aparecer erro de CORS, certifique-se de que os serviços foram reiniciados após adicionar o CORS
   - Se os serviços aparecerem offline, verifique se estão rodando nas portas corretas

---

## 🎨 Recursos Visuais

- **Design Moderno:** Interface bonita e responsiva
- **Cores Intuitivas:** Verde para sucesso, vermelho para erro, azul para informações
- **Responsivo:** Funciona bem em desktop e mobile

---

## 🔧 Solução de Problemas

### **Erro: "Failed to fetch"**
- Verifique se os serviços estão rodando
- Certifique-se de que os serviços foram reiniciados após adicionar CORS

### **Serviços aparecem offline**
- Verifique se estão rodando nas portas 5001 e 5002
- Tente acessar diretamente: http://localhost:5001/users/ no navegador

### **CORS ainda não funciona**
- Reinicie os serviços completamente
- Verifique se o código CORS foi adicionado corretamente nos arquivos `app.py`

---

**Divirta-se testando! 🎉**


