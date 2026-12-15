import socket 
from protocolo import TratamentoJson
from infos_gerais import *

HOST = "127.0.0.1"
port = 5000

def informacoes_sistema(opcao):
    if opcao == "1":
        return obter_info_cpu()
    elif opcao == "2":
        return obter_info_memoria()
    elif opcao == "3":
        return obter_info_disco()
    elif opcao == "4":
        return obter_info_processos()
    elif opcao == "5":
        return obter_info_processos_top5()
    elif opcao == "6":
        return obter_info_rede()
    elif opcao == "7":
        return obter_info_sistema()
    else:
        return {"erro": "Opção inválida"}


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, port))
    s.listen()

    print(f"Servidor TCP escutando em {HOST}:{port}")
    try:
        while True:
            try:
                conn, addr = s.accept()
                with conn:
                    tratamento = TratamentoJson(conn)
                    print(f"Conexão estabelecida com {addr}")
                    while True:
                        data = tratamento.receber()
                        if not data:
                            print(f"Conexão encerrada com {addr}")
                            break

                        print(f"Recebido: {data}")

                        opcao = data.get("opcao")
                        info = informacoes_sistema(opcao)
            
                        tratamento.enviar(info)
            except ConnectionResetError as e:
                print(f"Erro de conexão com o cliente: {e}")
    except KeyboardInterrupt:
        print("\nEncerrando o servidor.")
    
