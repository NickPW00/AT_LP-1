import sys
from scapy.all import sniff, conf, IP, TCP, Raw

conf.use_pcap = True
INTERFACE = "lo"
PORTA = int(sys.argv[1]) # 8080 (sem TLS) ou 4443 (com TLS)

def mostrar_payload(pkt):
    if pkt.haslayer(Raw):
        dados = pkt[Raw].load
        print(f"{pkt[IP].src}:{pkt[TCP].sport} -> {pkt[IP].dst}:{pkt[TCP].dport} | {len(dados)} bytes")
        print(dados[:120])
        print()

pacotes = sniff(iface=INTERFACE, filter=f"tcp port {PORTA}", prn=mostrar_payload, timeout=15)
print(f"Total capturado: {len(pacotes)} pacotes")