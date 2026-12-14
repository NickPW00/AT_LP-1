import socket

HOST = "127.0.0.1"
port = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, port))
    while True:
        try:
            message = input("Digite uma mensagem para enviar ao servidor ou vazio para sair: ")
            if message.lower() == '':
                break
            s.sendall(message.encode())
            data = s.recv(1024)
            print(f"Recebido do servidor: {data.decode()}")
        except KeyboardInterrupt:
            print("\nEncerrando o cliente.")
            break
        except BrokenPipeError as e:
            print(f"Erro de conexão com o servidor: {e}")
            break