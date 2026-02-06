from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP

print("=== Simple Packet Sniffer (Educational Purpose) ===")

def packet_callback(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        print("\nSource IP      :", src_ip)
        print("Destination IP :", dst_ip)

        if TCP in packet:
            print("Protocol       : TCP")
            print("Payload        :", bytes(packet[TCP].payload)[:30])
        elif UDP in packet:
            print("Protocol       : UDP")
            print("Payload        :", bytes(packet[UDP].payload)[:30])
        else:
            print("Protocol       : Other")

        print("----------------------------------")

# Start sniffing (only 10 packets for safety)
sniff(count=10, prn=packet_callback)
