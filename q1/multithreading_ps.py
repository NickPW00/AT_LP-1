import time
from concurrent.futures import ThreadPoolExecutor
from port_scanner import montar_consultas, scan_ports 

NUM_PROCESSOS = 50

subnet = "192.168.0.0/24"
portas = {"FTP1": 20, "FTP2": 21, "SSH": 22, "Telnet": 23, "SMTP": 25, "DNS": 53, "HTTP": 80, "POP3": 110, "IMAP": 143, "HTTPS": 443}

if __name__ == "__main__":
    print(f"Número de processos: {NUM_PROCESSOS}")
    consultas = montar_consultas(subnet, portas)
    inicio_tempo = time.perf_counter()
    with ThreadPoolExecutor(max_workers=NUM_PROCESSOS) as executor:
        executor.map(scan_ports, consultas)
    fim_tempo = time.perf_counter()
    print(f"Tempo: {fim_tempo - inicio_tempo:.2f} segundos")