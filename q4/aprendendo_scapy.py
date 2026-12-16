from scapy.all import IP, TCP, ls

p = IP(dst="127.0.0.1") / TCP(dport=5000, flags="S")
print(repr(p)) # <IP  frag=0 proto=tcp dst=127.0.0.1 |<TCP  dport=5000 flags=S |>>
print(p.summary()) # IP / TCP 127.0.0.1:ftp_data > 127.0.0.1:5000 S
print(p.show())
print(ls(TCP))
print()
print(ls(p[TCP]))

print(f"\n{'='*50}\n")

p = IP(dst="127.0.0.1") / TCP(sport=40000, dport=5000, flags="SA", seq=1000, ack=501)
print(repr(p)) # <IP  frag=0 proto=tcp dst=127.0.0.1 |<TCP  dport=5000 flags=S |>>
print(p.summary()) # IP / TCP 127.0.0.1:ftp_data > 127.0.0.1:5000 S
print(p.show())
print(ls(TCP))
print()
print(ls(p[TCP]))
print(f"{p[IP].src}:{p[TCP].sport} -> {p[IP].dst}:{p[TCP].dport} flags={p[TCP].flags}")
print(int(TCP(flags="PA").flags))


print(f"\n{'='*50}\n")

p = IP(dst="127.0.0.1") / TCP(sport=40000, dport=5000, flags="S", seq=1000, ack=0)
print(repr(p)) # <IP  frag=0 proto=tcp dst=127.0.0.1 |<TCP  dport=5000 flags=S |>>
print(p.summary()) # IP / TCP 127.0.0.1:ftp_data > 127.0.0.1:5000 S
print(p.show())
print(ls(TCP))
print()
print(ls(p[TCP]))
print(f"{p[IP].src}:{p[TCP].sport} -> {p[IP].dst}:{p[TCP].dport} flags={p[TCP].flags}")
print(int(TCP(flags="PA").flags))
