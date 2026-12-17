# 03 · Packet Sniffing & Spoofing

**Relatório completo:** [relatorio.pdf](relatorio.pdf) · **Enunciado:** [SEED Labs – Sniffing & Spoofing](https://seedsecuritylabs.org/Labs_20.04/Networking/Sniffing_Spoofing/)

Captura e falsificação de pacotes em duas camadas de abstração: primeiro com **Scapy (Python)**, depois em **C com libpcap e raw sockets**.

## Código

| Arquivo | O que faz |
|---------|-----------|
| [sniffer.py](codigo/sniffer.py) | Sniffer ICMP com Scapy |
| [sniffer_filtros.py](codigo/sniffer_filtros.py), [sniffer_tcp23.py](codigo/sniffer_tcp23.py), [sniffer_subnet.py](codigo/sniffer_subnet.py) | Filtros BPF: ICMP, TCP de um host para a porta 23, sub-rede `128.230.0.0/16` |
| [spoof_icmp.py](codigo/spoof_icmp.py) | Echo-request com IP de origem falsificado |
| [sniff_spoof.py](codigo/sniff_spoof.py) | Responde a qualquer echo-request com um echo-reply forjado |
| [sniffer.c](codigo/sniffer.c) | Sniffer em C com libpcap (`pcap_open_live` → `pcap_compile` → `pcap_setfilter` → `pcap_loop`) |
| [spoof.c](codigo/spoof.c) | Spoofing ICMP com raw socket + `IP_HDRINCL` e cálculo de checksum |
| [sniff_spoof.c](codigo/sniff_spoof.c) | Sniff-and-spoof em C (pcap + raw socket) |

## Destaques

- **Senha Telnet capturada em texto plano:** o sniffer em C mostrou o login `seed` / `dees` caractere por caractere (Task 2.1C).
- **Spoofing:** o host de destino respondeu a pacotes vindos de `1.2.3.4`, e um echo-request forjado chegou até `8.8.8.8` (Task 2.2).
- **Sniff-and-spoof:** pings para hosts inexistentes "responderam", e o ping para o `8.8.8.8` mostrou respostas duplicadas (TTL 63 legítimo vs. TTL 64 forjado).
- **Traceroute** feito à mão, incrementando o TTL com Scapy.
- Também respondi às questões teóricas: por que raw sockets exigem `CAP_NET_RAW`, onde cada programa falha sem root, e quando o kernel calcula o checksum IP sozinho e quando é preciso calcular o do ICMP.

## Desafios de ambiente (Apple Silicon)

- `struct iphdr`/`icmphdr` não compilavam no ARM64, então defini as structs de cabeçalho no próprio código.
- O container atacante não tinha `gcc`, então compilei nos hosts e copiei os arquivos com `docker cp`.
- `network_mode: host` no macOS não expõe a bridge como no Linux, então foi preciso identificar as interfaces com `ip addr`.
