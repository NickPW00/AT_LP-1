import socket
import ipaddress
import time
import socket, sys

subnet = "192.168.0.0/24"
portas = {"FTP1": 20, "FTP2": 21, "SSH": 22, "Telnet": 23, "SMTP": 25, "DNS": 53, "HTTP": 80, "POP3": 110, "IMAP": 143, "HTTPS": 443}

def montar_consultas(subnet, portas):
    network = ipaddress.ip_network(subnet, strict=False)
    subredes = list(network.hosts())
    redes_portas = []
    for subrede in subredes:
        for key, porta in portas.items():
            futura_consulta = (str(subrede), porta)
            redes_portas.append(futura_consulta)
    return redes_portas


def scan_ports(consulta):
    ip, port = consulta
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3)
            result = sock.connect_ex((ip, port))
            if result == 0:
                print(f"{ip}:{port}: Aberta")
    except KeyboardInterrupt:
        print("Ctrl+C digitado")
        sys.exit()
    except socket.gaierror:
        print("Hostname não pode ser resolvido")
        sys.exit()
    except socket.error:
        print("Não foi possível conectar ao servidor")
        sys.exit()

if __name__ == "__main__":
    consultas = montar_consultas(subnet, portas)
    time_init = time.perf_counter()
    for i in consultas:
        scan_ports(i)
    time_finish = time.perf_counter()
    total =  time_finish - time_init
    print(f"Tempo: {total:.2f} segundos")