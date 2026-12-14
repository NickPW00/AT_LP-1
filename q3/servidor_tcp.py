import socket 

HOST = "127.0.0.1"
port = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, port))
    s.listen()
    print(f"Servidor TCP escutando em {HOST}:{port}")

    try:
        while True:
            conn, addr = s.accept()
            with conn:
                print(f"Conexão estabelecida com {addr}")
                while True:
                    data = conn.recv(1024)
                    print(data)
                    if not data:
                        print(f"Conexão encerrada com {addr}")
                        break
                    print(f"Recebido: {data.decode()}")
                    conn.sendall(data)
    except KeyboardInterrupt:
        print("\nEncerrando o servidor.")
