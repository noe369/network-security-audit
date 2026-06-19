"""
test_scanner.py
Script de test pour scanner.py — découverte d'appareils + scan de ports.
"""

from scanner import discover_hosts, scan_ports

# Remplace par TA propre plage réseau
NETWORK_RANGE = "192.168.1.0/24"

print(f"Scan en cours sur {NETWORK_RANGE}...\n")

devices = discover_hosts(NETWORK_RANGE)
print(f"{len(devices)} appareil(s) trouvé(s).\n")

# On teste le scan de ports sur UN SEUL appareil pour l'instant : ta box
TARGET_IP = "192.168.1.254"

print(f"Scan des ports sur {TARGET_IP}...\n")

open_ports = scan_ports(TARGET_IP)

if open_ports:
    print(f"{len(open_ports)} port(s) ouvert(s) trouvé(s) :\n")
    for p in open_ports:
        print(f"  Port {p['port']}/{p['protocol']} - {p['service']} - {p['version']}")
else:
    print("Aucun port ouvert détecté (ou appareil injoignable).")