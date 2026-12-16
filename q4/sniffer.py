from scapy.all import sniff, conf, IP, TCP

DICIONARIO_FLAGS = {"S": "SYN", "SA": "SYN-ACK", "A": "ACK"}
INTERFACE_MONITORADA = "lo"

def mostrar_conexoes(pkt):
    pacote_tcp = pkt[TCP]
    pacote_ip = pkt[IP]

    print(f"Etapa: {DICIONARIO_FLAGS.get(str(pacote_tcp.flags))}")
    print(f"{pacote_ip.src}:{pacote_tcp.sport} -> {pacote_ip.dst}:{pacote_tcp.dport}")
    print(f"seq={pacote_tcp.seq}; ack={pacote_tcp.ack}")
    print(pacote_tcp.options)
    print()


conf.use_pcap = True
pkt = sniff(iface=INTERFACE_MONITORADA, filter="tcp port 5000", prn=mostrar_conexoes, count=3)
mss_coletado_cliente = dict(pkt[0][TCP].options).get("MSS")
mss_coletado_servidor = dict(pkt[1][TCP].options).get("MSS")
print("Maximum Segment Size (MSS) anunciado pelo cliente:", mss_coletado_cliente)
print("Maximum Segment Size (MSS) anunciado pelo servidor:", mss_coletado_servidor)
print("MSS que será utilizado na conexão:", min(mss_coletado_cliente, mss_coletado_servidor))
