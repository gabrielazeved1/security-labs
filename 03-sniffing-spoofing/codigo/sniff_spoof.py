from scapy.all import *

def spoof_reply(pkt):
    if ICMP in pkt and pkt[ICMP].type == 8:
        print(f"Sniffed request: {pkt[IP].src} -> {pkt[IP].dst}")
        ip = IP(src=pkt[IP].dst, dst=pkt[IP].src)
        icmp = ICMP(type=0, id=pkt[ICMP].id, seq=pkt[ICMP].seq)
        data = pkt[Raw].load if Raw in pkt else b""
        send(ip / icmp / data, verbose=0)
        print(f"Spoofed reply sent: {pkt[IP].dst} -> {pkt[IP].src}")

print("Sniffing e spoofing ativos...")
sniff(iface="br-23203ddf4e1d", filter="icmp", prn=spoof_reply)
