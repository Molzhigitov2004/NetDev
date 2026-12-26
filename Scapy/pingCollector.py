#!/usr/bin/env python3
import sys
from scapy.all import *

conf.verb = 0  # silence Scapy's send/receive noise

destination = sys.argv[1]
port = int(sys.argv[2]) if len(sys.argv) > 2 else 80

def summary(ans, field="%IP.src%"):
    for sent, recv in ans:
        print("  " + recv.sprintf(field + " is alive"))
    if not ans:
        print("  (no replies)")

print("** ICMP Ping **")
summary(sr(IP(dst=destination)/ICMP(), timeout=2)[0])

print(f"** TCP Ping (port {port}) **")
summary(sr(IP(dst=destination)/TCP(dport=port, flags="S"), timeout=2)[0])

print("** UDP Ping **")
summary(sr(IP(dst=destination)/UDP(dport=0), timeout=2)[0])

print("** ARP Ping **")
summary(arping(destination, timeout=2)[0], "%ARP.psrc%")
