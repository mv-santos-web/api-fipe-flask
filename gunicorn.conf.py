# Configuração do Gunicorn para produção
bind = "127.0.0.1:8000"
workers = 4
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2
max_requests = 1000
max_requests_jitter = 100
preload_app = True
accesslog = "/var/log/api-placa-fipe/access.log"
errorlog = "/var/log/api-placa-fipe/error.log"
loglevel = "info"
