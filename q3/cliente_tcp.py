import socket
from protocolo import TratamentoJson

HOST = "127.0.0.1"
port = 5000

TEXTO_AJUDA = f"""
Escolha uma das opções abaixo para solicitar ao servidor:
    1 - CPU
    2 - Memória
    3 - Disco
    4 - Processos
    5 - Top 5 Processos por uso de CPU;
    6 - Rede
    7 - Sistema
    0 - Sair
"""

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, port))
    tratamento = TratamentoJson(client)
    print(TEXTO_AJUDA)
    while True:
        try:
            mensagem = input("Digite sua escolha: ")
            if mensagem.lower() == '0':
                print("\nEncerrando o cliente.")
                break

            mensagem = {"opcao": mensagem}
            tratamento.enviar(mensagem)
            data = tratamento.receber()
            print(f"Recebido do servidor: {data}")
        except KeyboardInterrupt:
            print("\nEncerrando o cliente.")
            break
        except BrokenPipeError as e:
            print(f"Erro de conexão com o servidor: {e}")
            break