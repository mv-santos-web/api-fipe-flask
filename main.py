from app.api import app
import ssl
import os

if __name__ == '__main__':
    # Criar diretório para certificados se não existir
    cert_dir = 'certs'
    if not os.path.exists(cert_dir):
        os.makedirs(cert_dir)
    
    # Caminhos dos certificados
    cert_file = os.path.join(cert_dir, 'cert.pem')
    key_file = os.path.join(cert_dir, 'key.pem')
    
    # Gerar certificado autoassinado se não existir
    if not os.path.exists(cert_file) or not os.path.exists(key_file):
        print("Gerando certificado SSL autoassinado...")
        os.system(f'openssl req -x509 -newkey rsa:4096 -keyout {key_file} -out {cert_file} -days 365 -nodes -subj "/C=BR/ST=SP/L=SaoPaulo/O=MVWebSolutions/CN=localhost"')
        print(f"Certificado gerado em {cert_dir}/")
    
    # Iniciar servidor com SSL
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(cert_file, key_file)
    
    print("Servidor iniciado com HTTPS em https://localhost:5000")
    print("Acesse a documentação em: https://localhost:5000")
    app.run(host='0.0.0.0', port=5000, ssl_context=context)