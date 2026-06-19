"""
generate_demo_report.py
Genere un rapport HTML de demonstration a partir de donnees FICTIVES,
sans lancer de vrai scan nmap.

Utilite :
- Permet de voir a quoi ressemble le rapport sans avoir nmap installe
- Sert a generer une capture d'ecran pour le README sans exposer
  les vraies donnees du reseau personnel de l'auteur
"""

from scanner import assess_risk
from report_generator import generate_html_report

# Jeu de donnees fictif, realiste, sans information personnelle
demo_devices = [
    {
        'ip': '192.168.1.1',
        'hostname': 'routeur-principal.lan',
        'vendor': 'TP-Link',
        'open_ports': [
            {'port': 53, 'protocol': 'tcp', 'service': 'domain', 'version': 'dnsmasq 2.80'},
            {'port': 80, 'protocol': 'tcp', 'service': 'http', 'version': 'lighttpd'},
            {'port': 443, 'protocol': 'tcp', 'service': 'http', 'version': 'lighttpd'},
        ]
    },
    {
        'ip': '192.168.1.15',
        'hostname': 'PC-BUREAU.lan',
        'vendor': 'Dell Inc.',
        'open_ports': [
            {'port': 135, 'protocol': 'tcp', 'service': 'msrpc', 'version': 'Microsoft Windows RPC'},
            {'port': 139, 'protocol': 'tcp', 'service': 'netbios-ssn', 'version': 'Microsoft Windows netbios-ssn'},
            {'port': 445, 'protocol': 'tcp', 'service': 'microsoft-ds', 'version': ''},
            {'port': 3389, 'protocol': 'tcp', 'service': 'ms-wbt-server', 'version': 'Microsoft Terminal Services'},
        ]
    },
    {
        'ip': '192.168.1.22',
        'hostname': 'imprimante-salon.lan',
        'vendor': 'HP Inc.',
        'open_ports': [
            {'port': 80, 'protocol': 'tcp', 'service': 'http', 'version': 'HP embedded web server'},
            {'port': 9100, 'protocol': 'tcp', 'service': 'jetdirect', 'version': ''},
        ]
    },
    {
        'ip': '192.168.1.30',
        'hostname': 'smartphone-android.lan',
        'vendor': 'Samsung Electronics',
        'open_ports': []
    },
    {
        'ip': '192.168.1.40',
        'hostname': 'camera-exterieure.lan',
        'vendor': 'Hikvision',
        'open_ports': [
            {'port': 23, 'protocol': 'tcp', 'service': 'telnet', 'version': ''},
            {'port': 554, 'protocol': 'tcp', 'service': 'rtsp', 'version': ''},
        ]
    },
    {
        'ip': '192.168.1.50',
        'hostname': 'TV-salon.lan',
        'vendor': 'Samsung Electronics',
        'open_ports': []
    },
]

# On enrichit chaque port avec son niveau de risque, comme le ferait main.py
for device in demo_devices:
    for port_info in device['open_ports']:
        risk_level, risk_explanation = assess_risk(port_info['port'])
        port_info['risk_level'] = risk_level
        port_info['risk_explanation'] = risk_explanation


if __name__ == "__main__":
    report_path = generate_html_report(
        demo_devices,
        network_range="192.168.1.0/24 (donnees de demonstration)",
        output_path="rapport_demo.html"
    )
    print(f"Rapport de demonstration genere : {report_path}")
    print("Ouvre ce fichier dans ton navigateur pour la capture d'ecran.")