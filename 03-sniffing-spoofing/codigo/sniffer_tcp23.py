from scapy.all import *

def print_pkt(pkt):
    print(f"Src: {pkt[IP].src} -> Dst: {pkt[IP].dst}:{pkt[TCP].dport}")

sniff(
    iface="br-23203ddf4e1d",
    filter="tcp and src host 10.9.0.5 and dst port 23",
    prn=print_pkt,
    count=5,
)
