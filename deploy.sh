#!/bin/bash

# Script de Deploy para API Placa FIPE em VPS Ubuntu
# Uso: ./deploy.sh SEU_IP_PUBLICO

set -e

# Verificar se o IP foi fornecido
if [ $# -eq 0 ]; then
    echo "Erro: Forneça o IP público da VPS"
    echo "Uso: ./deploy.sh SEU_IP_PUBLICO"
    exit 1
fi

IP_PUBLICO=$1
APP_DIR="/opt/api-placa-fipe"
SERVICE_NAME="api-placa-fipe"

echo "=== Iniciando deploy da API Placa FIPE ==="
echo "IP Público: $IP_PUBLICO"
echo "Diretório da aplicação: $APP_DIR"

# Atualizar sistema
echo "Atualizando sistema..."
sudo apt update && sudo apt upgrade -y

# Instalar dependências
echo "Instalando dependências..."
sudo apt install -y python3 python3-pip python3-venv nginx openssl

# Criar diretório da aplicação
echo "Criando diretório da aplicação..."
sudo mkdir -p $APP_DIR
sudo mkdir -p /var/log/api-placa-fipe

# Copiar arquivos da aplicação (assumindo que o script está sendo executado do diretório do projeto)
echo "Copiando arquivos da aplicação..."
sudo cp -r . $APP_DIR/
sudo chown -R www-data:www-data $APP_DIR

# Criar ambiente virtual
echo "Criando ambiente virtual..."
sudo -u www-data python3 -m venv $APP_DIR/venv

# Instalar dependências Python
echo "Instalando dependências Python..."
sudo -u www-data $APP_DIR/venv/bin/pip install -r $APP_DIR/requirements.txt

# Gerar certificado SSL autoassinado para o IP
echo "Gerando certificado SSL autoassinado para IP: $IP_PUBLICO..."
sudo openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout /etc/ssl/private/api-placa-fipe.key \
    -out /etc/ssl/certs/api-placa-fipe.crt \
    -subj "/C=BR/ST=SP/L=SaoPaulo/O=API Placa FIPE/CN=$IP_PUBLICO"

# Configurar Nginx
echo "Configurando Nginx..."
sudo sed "s/SEU_IP_PUBLICO/$IP_PUBLICO/g" $APP_DIR/nginx-config.conf > /etc/nginx/sites-available/api-placa-fipe

# Habilitar site no Nginx
sudo ln -sf /etc/nginx/sites-available/api-placa-fipe /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Testar configuração do Nginx
sudo nginx -t

# Configurar serviço systemd
echo "Configurando serviço systemd..."
sudo cp $APP_DIR/api-placa-fipe.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable $SERVICE_NAME

# Iniciar serviços
echo "Iniciando serviços..."
sudo systemctl restart nginx
sudo systemctl start $SERVICE_NAME

# Verificar status dos serviços
echo "Verificando status dos serviços..."
sudo systemctl status nginx --no-pager
sudo systemctl status $SERVICE_NAME --no-pager

echo ""
echo "=== Deploy concluído com sucesso! ==="
echo "Sua API está disponível em: https://$IP_PUBLICO"
echo "Acesse a documentação em: https://$IP_PUBLICO"
echo ""
echo "Para usar a API, faça requisições com o token:"
echo "Authorization: Bearer apifipefelipe2026"
echo ""
echo "Exemplo de consulta:"
echo "curl -k -H 'Authorization: Bearer apifipefelipe2026' https://$IP_PUBLICO/consults/ABC1234"
echo ""
echo "Logs da API:"
echo "sudo journalctl -u $SERVICE_NAME -f"
echo ""
echo "Logs do Nginx:"
echo "sudo tail -f /var/log/nginx/api-placa-fipe-access.log"
echo "sudo tail -f /var/log/nginx/api-placa-fipe-error.log"
