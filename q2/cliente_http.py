# cliente_ssl.py
# O código exibe a cifra utilizada pelo servidor para estabelecer a conexão segura com o cliente, 
# garantindo a confidencialidade, integridade e autenticidade dos dados utilizando OpenSSL

import ssl, socket
from pathlib import Path 

#HOST, PORTA = "example.com", 443
HOST, PORTA = "127.0.0.1", 4443 # Utilizado para o teste com o servidor TLS
CAMINHO_CERT = Path(__file__).parent / "cert.pem"

def enviar_requisicao(sock):
    requisicao = (
        f"GET / HTTP/1.1\r\nHost: {HOST}\r\nConnection: close\r\n\r\n"
    )
    sock.sendall(requisicao.encode("utf-8"))

def receber_resposta(sock):
    # bytearray funciona como uma "lista mutável de bytes", permitindo usar o método .extend(dados) 
    # para ir acumulando os pedaços que chegam da rede de forma muito mais eficiente e limpa
    resposta = bytearray()
    while True:
        dados = sock.recv(4096)
        if not dados:
            break
        resposta.extend(dados)
    return resposta

def exibir_resposta(resposta):
    print("\nResposta recebida do servidor:")
    print(resposta.decode("utf-8", errors="ignore"))

if __name__ == "__main__":
    try:
        print(f"Tentando estabelecer conexão segura com {HOST}:{PORTA} ...")
        with socket.create_connection((HOST, PORTA), timeout=10) as sock:
            print("Conexão segura com o servidor estabelecida com sucesso!")
            resposta = receber_resposta(sock)
            exibir_resposta(resposta)
    except socket.gaierror as ex:
        print(f"Erro de DNS: não foi possível resolver o host '{HOST}' - {ex}")
    except socket.timeout as ex:
        print(f"Erro: timeout ({ex})")
    except socket.error as ex:
        print(f"Erro de Socket/Conexão: {ex}")
    except Exception as ex:
        print(f"Erro inesperado: {ex}")            