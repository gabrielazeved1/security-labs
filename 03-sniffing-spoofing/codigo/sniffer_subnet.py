from scapy.all import *

def print_pkt(pkt):
    print(f"Src: {pkt[IP].src} -> Dst: {pkt[IP].dst}")

sniff(iface="br-23203ddf4e1d", filter="net 128.230.0.0/16", prn=print_pkt, count=5)
