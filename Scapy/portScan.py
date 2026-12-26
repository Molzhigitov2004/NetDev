#!/usr/bin/env python3
from scapy.all import *
import sys


def tcp_scan(destination, start, end):
    result = []
    for dport in range(start, end + 1):
        ans, unans = sr(IP(dst=destination)/TCP(sport=666, dport=dport, flags="S"), timeout=1, verbose=0)
        for sending, returned in ans:
            if 'SA' in str(returned[TCP].flags):
                result.append(destination + " port " + str(sending[TCP].dport) + " is open.")
    return result


def main():
    destination = sys.argv[1]
    start = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    end = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
    scan_result = tcp_scan(destination, start, end)
    for line in scan_result:
        print(line)


if __name__ == "__main__":
    main()
