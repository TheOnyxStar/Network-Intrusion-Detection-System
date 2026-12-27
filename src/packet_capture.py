

from scapy.all import *
import csv

packets=rdpcap("/Users/deanpark/network-ids/tests/dummyfile.pcap")

# Reads the pcap file and prints packet information


# for packet in packets:

    # timestamp = packet.time
    # srcip= packet[IP].src if IP in packet else None
    # dstip= packet[IP].dst if IP in packet else None
    # srcport = packet[TCP].sport if TCP in packet else (packet[UDP].sport if UDP in packet else None)
    # dstport= packet[TCP].dport if TCP in packet else (packet[UDP].dport if UDP in packet else None)
    # protocol= packet[IP].proto if IP in packet else None
    # pcktlen= len(packet)

    # print(f"""
    # timestamp: {round(timestamp, 0)}
    # srcip: {srcip}
    # dstip: {dstip}

    # srcport: {srcport}

    # dstport: {dstport}
    # protocol: {protocol}
    # packet length: {pcktlen}
    # """)

# Extracs packet informatioin and stores it in a list of dictionaries
all_packets = []

for packet in packets:


    timestamp = packet.time
    srcip= packet[IP].src if IP in packet else None
    dstip= packet[IP].dst if IP in packet else None
    srcport = packet[TCP].sport if TCP in packet else (packet[UDP].sport if UDP in packet else None)
    dstport= packet[TCP].dport if TCP in packet else (packet[UDP].dport if UDP in packet else None)
    protocol= packet[IP].proto if IP in packet else None
    pcktlen= len(packet)

    packet_data = {
    "timestamp": round(timestamp, 0),
    "srcip": srcip,
    "srcport": srcport,
    "dstip": dstip,
    "dstport": dstport,
    "protocol": protocol,
    "packet length": pcktlen,
}
    
    all_packets.append(packet_data)

print(all_packets)
