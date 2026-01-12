# API Placa FIPE - Deploy em VPS Ubuntu

Este projeto consiste em uma API Flask para consulta de informações de veículos através da placa usando dados da FIPE.

## Estrutura do Projeto

```
api-placa-fipe/
├── app/
│   ├── __init__.py
│   ├── api.py              # Aplicação Flask principal
│   ├── scrapper.py         # Web scraping para obter dados
│   └── routes/
│       ├── __init__.py
│       └── consults.py     # Rotas da API
├── app/templates/
│   └── docs.html           # Documentação da API
├── main.py                 # Servidor de desenvolvimento
├── wsgi.py                 # Entry point para produção
├── requirements.txt        # Dependências Python
├── gunicorn.conf.py       # Configuração do Gunicorn
├── nginx-config.conf       # Configuração do Nginx
├── api-placa-fipe.service  # Serviço systemd
└── deploy.sh              # Script de deploy automatizado
```

## Deploy em VPS Ubuntu (Hostinger)

### Pré-requisitos

- VPS Ubuntu com acesso SSH
- IP público da VPS
- Permissões de sudo

### Passos para Deploy

1. **Enviar arquivos para a VPS:**
   ```bash
   scp -r ./api-placa-fipe/* root@SEU_IP_PUBLICO:/tmp/api-placa-fipe/
   ```

2. **Acessar a VPS e executar o deploy:**
   ```bash
   ssh root@SEU_IP_PUBLICO
   cd /tmp/api-placa-fipe
   chmod +x deploy.sh
   ./deploy.sh SEU_IP_PUBLICO
   ```

3. **O script de deploy irá:**
   - Atualizar o sistema
   - Instalar dependências (Python, Nginx, OpenSSL)
   - Criar ambiente virtual Python
   - Instalar dependências da aplicação
   - Gerar certificado SSL autoassinado para o IP
   - Configurar Nginx como reverse proxy
   - Criar e habilitar serviço systemd
   - Iniciar todos os serviços

### Acesso à API

Após o deploy, a API estará disponível em:

- **URL Principal:** `https://SEU_IP_PUBLICO`
- **Documentação:** `https://SEU_IP_PUBLICO`

### Autenticação

A API requer token Bearer para acesso:

```bash
curl -k -H "Authorization: Bearer apifipefelipe2026" https://SEU_IP_PUBLICO/consults/ABC1234
```

### Endpoints

- `GET /` - Documentação da API
- `GET /consults/{placa}` - Consultar informações do veículo

### Comandos Úteis

**Verificar status dos serviços:**
```bash
sudo systemctl status nginx
sudo systemctl status api-placa-fipe
```

**Verificar logs:**
```bash
# Logs da API
sudo journalctl -u api-placa-fipe -f

# Logs do Nginx
sudo tail -f /var/log/nginx/api-placa-fipe-access.log
sudo tail -f /var/log/nginx/api-placa-fipe-error.log
```

**Reiniciar serviços:**
```bash
sudo systemctl restart nginx
sudo systemctl restart api-placa-fipe
```

### Notas sobre SSL

- O deploy utiliza certificado SSL autoassinado gerado para o IP público
- Navegadores mostrarão aviso de segurança, mas a conexão é criptografada
- Para uso programático (curl, Postman, etc.), use a flag `-k` ou ignore o aviso de certificado

### Segurança

- Token fixo de autenticação: `apifipefelipe2026`
- Recomenda-se alterar o token em produção
- A API roda atrás do Nginx com HTTPS
- Firewall configurado para portas 80 e 443

### Troubleshooting

Se a API não responder:

1. Verifique se os serviços estão rodando:
   ```bash
   sudo systemctl status nginx api-placa-fipe
   ```

2. Verifique se as portas estão abertas:
   ```bash
   sudo netstat -tlnp | grep -E ':(80|443|8000)'
   ```

3. Verifique os logs para identificar erros

4. Reinicie os serviços se necessário:
   ```bash
   sudo systemctl restart nginx api-placa-fipe
   ```
