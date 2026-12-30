#!/usr/bin/env python3
import socket
import struct

HEADER_LENGTH = 24
RECORD_LENGTH = 48


def parse_packet(packet):
    # 1. Header: check the version, get the number of flows
    version, count = struct.unpack("!HH", packet[0:4])
    if version != 5:
        raise ValueError(f"not NetFlow v5: {version}")

    # 2. Records: cut out 48 bytes for every flow and read its fields
    #    The positions are the same as in the record table above
    flows = []
    for index in range(count):
        start = HEADER_LENGTH + index * RECORD_LENGTH
        record = packet[start:start + RECORD_LENGTH]

        input_interface, output_interface = struct.unpack("!HH", record[12:16])
        packet_count, byte_count = struct.unpack("!II", record[16:24])
        source_port, destination_port = struct.unpack("!HH", record[32:36])

        flow = {
            "source_ip": socket.inet_ntoa(record[0:4]),
            "destination_ip": socket.inet_ntoa(record[4:8]),
            "source_port": source_port,
            "destination_port": destination_port,
            "input_interface": input_interface,
            "output_interface": output_interface,
            "protocol": record[38],            # 1 = ICMP, 6 = TCP, 17 = UDP
            "packets": packet_count,
            "bytes": byte_count,
        }
        flows.append(flow)

    return flows


def main():
    # 1. Listen on UDP port 9995 on all interfaces
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("0.0.0.0", 9995))

    # 2. Wait for packets and print every flow
    while True:
        packet, sender = sock.recvfrom(1500)

        for flow in parse_packet(packet):
            source = f"{flow['source_ip']}:{flow['source_port']}"
            destination = f"{flow['destination_ip']}:{flow['destination_port']}"
            print(
                f"{source} -> {destination} proto {flow['protocol']} "
                f"{flow['packets']} pkts {flow['bytes']} bytes"
            )


main()
