"""
scanner.py
Module de scan réseau : découverte des appareils actifs et de leurs ports ouverts.
Utilise python-nmap, un wrapper autour du binaire nmap.
"""

import nmap
import sys
import shutil
import ipaddress

def check_nmap_installed():
    """
    Vérifie que le binaire nmap est accessible dans le PATH système.
    À appeler au tout début du programme pour échouer proprement
    si nmap n'est pas installé, plutôt que de laisser un crash cryptique
    survenir plus tard dans le scan.

    Returns:
        bool: True si nmap est trouvé, False sinon
    """
    return shutil.which('nmap') is not None


def validate_network_range(network_range):
    """
    Valide que la chaîne fournie est un format réseau CIDR valide
    (ex: "192.168.1.0/24"), pour éviter de lancer nmap avec une
    entrée invalide qui produirait une erreur peu claire.

    Args:
        network_range (str): la plage réseau à valider

    Returns:
        bool: True si le format est valide, False sinon
    """
    try:
        ipaddress.ip_network(network_range, strict=False)
        return True
    except ValueError:
        return False

def discover_hosts(network_range):
    """
    Découvre les appareils actifs sur le réseau local donné.

    Args:
        network_range (str): plage réseau au format CIDR, ex: "192.168.1.0/24"

    Returns:
        list[dict]: liste des appareils trouvés, chacun sous forme de dictionnaire
                     {ip, hostname, mac, vendor}
    """
    scanner = nmap.PortScanner()

    try:
        # -sn = scan de découverte uniquement (ping scan), pas de scan de ports
        scanner.scan(hosts=network_range, arguments='-sn')
    except nmap.PortScannerError as e:
        print(f"[ERREUR] Le scan nmap a échoué : {e}")
        sys.exit(1)

    hosts_found = []

    for ip in scanner.all_hosts():
        host_info = scanner[ip]

        hosts_found.append({
            'ip': ip,
            'hostname': host_info.hostname() or 'Inconnu',
            'mac': host_info['addresses'].get('mac', 'Non disponible'),
            'vendor': list(host_info['vendor'].values())[0] if host_info['vendor'] else 'Inconnu'
        })

    return hosts_found
def scan_ports(ip_address, port_range='1-1024'):
    """
    Scanne les ports ouverts sur une IP donnée.

    Args:
        ip_address (str): adresse IP de l'appareil à scanner
        port_range (str): plage de ports à scanner, ex: "1-1024"

    Returns:
        list[dict]: liste des ports ouverts trouvés, chacun sous forme
                     {port, protocol, service, state}
    """
    scanner = nmap.PortScanner()

    try:
        # -sV = détection de version de service (ex: "Apache 2.4.41")
        # -T4 = template de timing "agressif" (scan plus rapide, adapté à un réseau local)
        scanner.scan(hosts=ip_address, ports=port_range, arguments='-sV -T4')
    except nmap.PortScannerError as e:
        print(f"[ERREUR] Le scan de ports a échoué pour {ip_address} : {e}")
        return []

    open_ports = []

    if ip_address not in scanner.all_hosts():
        # L'appareil n'a pas répondu à ce scan (peut arriver : firewall, appareil
        # éteint entre les deux scans, etc.)
        return []

    host_info = scanner[ip_address]

    for protocol in host_info.all_protocols():  # ex: 'tcp', 'udp'
        ports = host_info[protocol].keys()

        for port in sorted(ports):
            port_data = host_info[protocol][port]

            if port_data['state'] == 'open':
                open_ports.append({
                    'port': port,
                    'protocol': protocol,
                    'service': port_data.get('name', 'inconnu'),
                    'version': port_data.get('product', '') + ' ' + port_data.get('version', ''),
                    'state': port_data['state']
                })

    return open_ports
# Base de connaissances simplifiée : ports connus pour présenter un risque
# de sécurité particulier sur un réseau domestique/d'entreprise.
# Source : pratiques courantes en audit réseau (ports historiquement exploités
# par des malwares, ou protocoles non chiffrés).
RISK_LEVELS = {
    21: ('high', 'FTP non chiffré — identifiants transmis en clair'),
    23: ('high', 'Telnet non chiffré — accès distant non sécurisé'),
    135: ('medium', 'RPC Windows — vecteur historique de propagation de malwares'),
    139: ('medium', 'NetBIOS — partage de fichiers Windows, souvent mal sécurisé'),
    445: ('high', 'SMB — exploité par WannaCry/NotPetya (2017), à surveiller de près'),
    3389: ('high', 'RDP — bureau à distance, cible fréquente de brute-force'),
    5900: ('medium', 'VNC — accès distant, vérifier la présence d\'un mot de passe fort'),
}

DEFAULT_RISK = ('low', 'Service standard, pas de risque connu particulier')


def assess_risk(port_number):
    """
    Évalue le niveau de risque associé à un port donné, à partir
    d'une base de connaissances simplifiée.

    Args:
        port_number (int): le numéro de port à évaluer

    Returns:
        tuple(str, str): (niveau de risque, explication courte)
                          niveau de risque ∈ {'high', 'medium', 'low'}
    """
    return RISK_LEVELS.get(port_number, DEFAULT_RISK)