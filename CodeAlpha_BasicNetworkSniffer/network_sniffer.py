from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw, Ether
packet_count = 0
stats = {
    "TCP": 0,
    "UDP": 0,
    "ICMP": 0,
    "Other": 0
}
def analyze_packet(packet):
    global packet_count
    if IP in packet:
        packet_count += 1
        source = packet[IP].src
        destination = packet[IP].dst
        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"
        else:
            protocol = "Other"
        stats[protocol] += 1
        print("\n================================")
        print("       PACKET CAPTURED")
        print("================================")
        print("Packet Number  :", packet_count)
        print("Source IP      :", source)
        print("Destination IP :", destination)
        print("Protocol       :", protocol)
        print("Packet Length  :", len(packet), "bytes")
        if Ether in packet:
            print("Source MAC     :", packet[Ether].src)
            print("Destination MAC:", packet[Ether].dst)
        print("\n--- IP HEADER ---")
        print("IP Version     :", packet[IP].version)
        print("TTL            :", packet[IP].ttl)
        print("IP Header Length:", packet[IP].ihl)
        if TCP in packet:
            print("\n--- TCP HEADER ---")
            print("Source Port    :", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)
            print("Sequence Number:", packet[TCP].seq)
            print("Acknowledgment :", packet[TCP].ack)
        elif UDP in packet:
            print("\n--- UDP HEADER ---")
            print("Source Port    :", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)
            print("UDP Length     :", packet[UDP].len)
        elif ICMP in packet:
            print("\n--- ICMP HEADER ---")
            print("ICMP Type      :", packet[ICMP].type)
            print("ICMP Code      :", packet[ICMP].code)
        if TCP in packet:
            print("Source Port    :", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)
        elif UDP in packet:
            print("Source Port    :", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)
        if Raw in packet:
            print("Payload        :", repr(bytes(packet[Raw].load[:80])))
def show_statistics():
    print("\n================================")
    print("       PACKET STATISTICS")
    print("================================")
    print("Total Packets :", packet_count)
    for protocol, count in stats.items():
        print(protocol, "Packets :", count)
def start_sniffer():
    print("\n===== BASIC NETWORK SNIFFER =====")
    print("1. All protocols")
    print("2. TCP")
    print("3. UDP")
    print("4. ICMP")
    choice = input("Select protocol: ")
    filters = {
        "1": None,
        "2": "tcp",
        "3": "udp",
        "4": "icmp"
    }
    if choice not in filters:
        print("Invalid choice!")
        return
    print("\nCapturing packets...")
    print("Press CTRL+C to stop.")
    try:
        sniff(
            filter=filters[choice],
            prn=analyze_packet,
            store=False
        )
    except KeyboardInterrupt:
        print("\nCapturing stopped.")
        show_statistics()
if __name__ == "__main__":
    start_sniffer()