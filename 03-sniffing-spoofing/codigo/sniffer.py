from scapy.all import *

def print_pkt(pkt):
    pkt.show()

pkt = sniff(iface="br-23203ddf4e1d", filter="icmp", prn=print_pkt)
