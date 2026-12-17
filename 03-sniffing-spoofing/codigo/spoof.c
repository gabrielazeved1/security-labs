#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <arpa/inet.h>
#include <stdlib.h>
#include <unistd.h>

struct ipheader {
    unsigned char  iph_ihl:4, iph_ver:4;
    unsigned char  iph_tos;
    unsigned short iph_len;
    unsigned short iph_ident;
    unsigned short iph_offset;
    unsigned char  iph_ttl;
    unsigned char  iph_protocol;
    unsigned short iph_chksum;
    struct in_addr iph_sourceip;
    struct in_addr iph_destip;
};

struct icmpheader {
    unsigned char  icmp_type;
    unsigned char  icmp_code;
    unsigned short icmp_chksum;
    unsigned short icmp_id;
    unsigned short icmp_seq;
};

unsigned short checksum(void *b, int len) {
    unsigned short *buf = b;
    unsigned int sum = 0;
    for (; len > 1; len -= 2) sum += *buf++;
    if (len == 1) sum += *(unsigned char *)buf;
    sum = (sum >> 16) + (sum & 0xFFFF);
    sum += (sum >> 16);
    return ~sum;
}

int main() {
    char buffer[1024];
    memset(buffer, 0, sizeof(buffer));

    struct ipheader *ip   = (struct ipheader *)buffer;
    struct icmpheader *icmp = (struct icmpheader *)(buffer + sizeof(struct ipheader));

    ip->iph_ver      = 4;
    ip->iph_ihl      = 5;
    ip->iph_ttl      = 64;
    ip->iph_protocol = 1;
    ip->iph_sourceip.s_addr = inet_addr("10.9.0.5");
    ip->iph_destip.s_addr   = inet_addr("8.8.8.8");
    ip->iph_len = htons(sizeof(struct ipheader) + sizeof(struct icmpheader));

    icmp->icmp_type   = 8;
    icmp->icmp_code   = 0;
    icmp->icmp_id     = htons(1);
    icmp->icmp_seq    = htons(1);
    icmp->icmp_chksum = checksum(icmp, sizeof(struct icmpheader));

    int sd = socket(AF_INET, SOCK_RAW, IPPROTO_RAW);
    if (sd < 0) { perror("socket error"); exit(-1); }

    int one = 1;
    setsockopt(sd, IPPROTO_IP, IP_HDRINCL, &one, sizeof(one));

    struct sockaddr_in sin;
    memset(&sin, 0, sizeof(sin));
    sin.sin_family = AF_INET;
    sin.sin_addr   = ip->iph_destip;

    if (sendto(sd, buffer, ntohs(ip->iph_len), 0,
               (struct sockaddr *)&sin, sizeof(sin)) < 0) {
        perror("sendto error"); exit(-1);
    }

    printf("Pacote spoofado enviado! Src: 1.2.3.4 -> Dst: 10.9.0.6\n");
    return 0;
}
