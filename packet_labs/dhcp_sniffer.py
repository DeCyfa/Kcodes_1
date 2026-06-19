from scapy.all import rdpcap, DHCP

print("Reading packets...")
packets = rdpcap('sample.pcap')

for pkt in packets:
    if pkt.haslayer(DHCP):
        # Extract options from DHCP layer
        options = pkt[DHCP].options
        for opt in options:
            if opt[0] == 'requested_addr':
                print(f"[+] Found Requested IP: {opt[1]}")
