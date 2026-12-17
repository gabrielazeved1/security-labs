# 04 · ARP Cache Poisoning & Man-in-the-Middle

**Relatório completo:** [relatorio.pdf](relatorio.pdf) · **Enunciado:** [SEED Labs – ARP Attack](https://seedsecuritylabs.org/Labs_20.04/Networking/ARP_Attack/)

O atacante **M** envenena o cache ARP das vítimas **A** e **B** para se colocar no meio da comunicação e alterar o tráfego em trânsito. Tudo foi implementado em Python com Scapy.

| Host | IP | Papel |
|------|----|-------|
| A | 10.9.0.5 | Vítima (cliente) |
| B | 10.9.0.6 | Vítima (servidor) |
| M | 10.9.0.105 | Atacante |

## Task 1: três formas de envenenar o cache

| Script | Técnica | Cache com entrada prévia | Cache vazio |
|--------|---------|:---:|:---:|
| [task1a_arp_request.py](codigo/task1a_arp_request.py) | ARP request (op=1) | ✅ | ✅ |
| [task1b_arp_reply.py](codigo/task1b_arp_reply.py) | ARP reply não solicitado (op=2) | ✅ | ❌ |
| [task1c_arp_gratuitous.py](codigo/task1c_arp_gratuitous.py) | ARP gratuitous (broadcast) | ✅ | ❌ |

O Linux só *atualiza* entradas a partir de replies e gratuitous ARP: ele não cria entradas novas (`arp_accept=0`). Também descobri que o `locktime` do kernel ignora atualizações logo depois de uma entrada ser confirmada.

## Task 2: MITM no Telnet

- [task2_arp_poison_continuous.py](codigo/task2_arp_poison_continuous.py) envenena A e B a cada 5 s.
- Com `ip_forward=0` o tráfego para em M. Com `ip_forward=1` ele flui, com o TTL caindo de 64 para 63 e um ICMP Redirect de M.
- [task2_mitm_telnet.py](codigo/task2_mitm_telnet.py) faz sniff-and-spoof e troca cada caractere digitado por `Z`, mantendo o tamanho do payload para não quebrar os números de sequência TCP.
- O filtro `ether src A or ether src B` evita que o script capture os próprios pacotes reenviados (o que causaria um laço infinito).

## Task 3: MITM no netcat

[task3_mitm_netcat.py](codigo/task3_mitm_netcat.py) troca `Gabriel` por `AAAAAAA` em trânsito. A mensagem enviada como "Ola Gabriel" chegou a B como "Ola AAAAAAA".

## Lições

- O ARP não tem autenticação: qualquer host da LAN pode se passar por outro.
- Mitigações em produção: entradas ARP estáticas, **DHCP snooping**, **Dynamic ARP Inspection** e, principalmente, protocolos com criptografia (SSH em vez de Telnet).
- Na depuração, um script antigo esquecido em segundo plano repassava o tráfego e "furava" o bloqueio com `ip_forward=0`. Isso me ensinou a sempre conferir `ps aux` antes de concluir que um ataque falhou.
