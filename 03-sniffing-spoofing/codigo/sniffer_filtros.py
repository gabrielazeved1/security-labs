from scapy.all import *

def print_pkt(pkt):
    print(f"Src: {pkt[IP].src} -> Dst: {pkt[IP].dst} | Proto: {pkt[IP].proto}")

sniff(iface="br-23203ddf4e1d", filter="icmp", prn=print_pkt, count=5)
