#!/usr/bin/env python3
import socket, time, os, sys

s = socket.socket()
s.connect(('10.9.0.5', 23))
s.settimeout(5)

time.sleep(0.8)
s.send(b'seed\r\n')
time.sleep(1.5)
s.send(b'dees\r\n')
time.sleep(4)

open('/tmp/ready4', 'w').close()
sys.stderr.write("[T4] LOGIN COMPLETO\n")
sys.stderr.flush()

for i in range(90):
    time.sleep(1)
    if os.path.exists('/tmp/done4'):
        break

s.close()
sys.stderr.write("[T4] FIM\n")
