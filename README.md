# Security Labs: ataques Web, de rede e TCP/IP

Laboratórios práticos de **segurança ofensiva e defensiva**: em cada um, uma vulnerabilidade é explorada de ponta a ponta e depois mitigada. Foram feitos na disciplina *Segurança de Sistemas Computacionais* (Engenharia de Computação, UFU, 2026) com base nos [SEED Labs](https://seedsecuritylabs.org/).

Cada lab tem um resumo do que foi feito, o código que escrevi e o relatório técnico completo em PDF.

## Laboratórios

| # | Lab | O que foi demonstrado | Ferramentas |
|---|-----|-----------------------|-------------|
| 01 | [SQL Injection](01-sql-injection/) | Bypass de login, alteração de salários e senhas via `UPDATE` injetado; correção com *prepared statements* | PHP, MySQL, curl |
| 02 | [Cross-Site Scripting (XSS)](02-xss/) | XSS armazenado, roubo de cookie de sessão, requisições forjadas, **worm auto-propagável** (estilo Samy); defesa com CSP | JavaScript, DevTools, CSP |
| 03 | [Packet Sniffing & Spoofing](03-sniffing-spoofing/) | Sniffers com filtros BPF, captura de senha Telnet em texto plano, spoofing ICMP, sniff-and-spoof | Python/Scapy, **C com libpcap e raw sockets** |
| 04 | [ARP Cache Poisoning](04-arp-cache-poisoning/) | Envenenamento de cache ARP (request, reply, gratuitous) e **Man-in-the-Middle** alterando tráfego Telnet e netcat em trânsito | Python/Scapy, tcpdump |
| 05 | [Ataques TCP/IP](05-tcp-ip-attacks/) | SYN Flood (Python vs C), SYN Cookies, TCP RST, **session hijacking** e **reverse shell** | Python/Scapy, C, raw sockets |

## Ambiente

- Containers **Docker** em rede isolada (`10.9.0.0/24`), com atacante, vítimas e servidores.
- Feito em um **Mac com Apple Silicon (ARM64)**, e não na VM x86 que o SEED pressupõe. Isso exigiu várias adaptações (rede do Docker no macOS, structs de rede definidas manualmente em C, compilação dentro dos containers), documentadas na seção "Dificuldades" de cada relatório.
- Para reproduzir, use o `Labsetup` oficial de cada lab no site do SEED (links nos READMEs) e copie os scripts da pasta `codigo/` para o volume compartilhado do container.

## Estrutura

```
NN-nome-do-lab/
├── README.md       # resumo: objetivo, ataques, contramedidas, aprendizados
├── relatorio.pdf   # relatório técnico completo (ABNT)
├── codigo/         # scripts e programas escritos para o lab
└── evidencias/     # saídas de terminal (quando houver)
```

## Créditos

- Relatórios feitos em dupla com **Gabriel Henrick Ribeiro de Sousa**.
- Enunciados e ambientes: [SEED Labs](https://seedsecuritylabs.org/), de Wenliang Du (Syracuse University), sob licença CC BY-NC-SA 4.0.

## Aviso

Todo o conteúdo tem **fins educacionais** e foi executado só em ambientes isolados, preparados para isso. Não use essas técnicas em sistemas sem autorização explícita.
