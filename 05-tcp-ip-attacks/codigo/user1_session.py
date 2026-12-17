#!/usr/bin/env python3
import socket, time, os

s = socket.socket()
s.connect(('10.9.0.5', 23))
s.settimeout(5)

time.sleep(0.8)
s.send(b'seed\r\n')
time.sleep(1.5)
s.send(b'dees\r\n')
time.sleep(3.5)

open('/tmp/ready', 'w').close()
print("[user1] Login completo, aguardando sinal para enviar comando...")

for _ in range(30):
    if os.path.exists('/tmp/go'):
        break
    time.sleep(0.5)

print("[user1] Enviando comando 'id'...")
s.send(b'id\r\n')
time.sleep(10)
try:
    data = s.recv(4096)
    print(data.decode(errors='ignore'))
except:
    pass
s.close()
