"""
main.py
Point d'entrée du script d'audit de sécurité réseau.

⚠️ AVERTISSEMENT LÉGAL/ÉTHIQUE ⚠️
Ce script ne doit être utilisé QUE sur des réseaux dont vous êtes propriétaire
ou pour lesquels vous avez une autorisation explicite. Scanner un réseau
sans autorisation peut constituer une infraction pénale (Art. 323-1 du
Code pénal français, et équivalents dans d'autres juridictions).
"""

import sys
from scanner import discover_hosts, scan_ports, assess_risk, check_nmap_installed, validate_network_range
from report_generator import generate_html_report

# ⚠️ Remplace par TA propre plage réseau locale (trouvée via `ipconfig`)
NETWORK_RANGE = "192.168.1.0/24"


def run_audit(network_range):
    """
    Lance l'audit complet : découverte des appareils puis scan de ports
    pour chacun d'entre eux.

    Args:
        network_range (str): plage réseau au format CIDR

    Returns:
        list[dict]: liste des appareils, chacun enrichi avec sa liste de ports ouverts
    """
    print(f"[1/3] Découverte des appareils sur {network_range}...")
    devices = discover_hosts(network_range)
    print(f"      -> {len(devices)} appareil(s) trouvé(s).\n")

    print(f"[2/3] Scan des ports sur chaque appareil...")

    for index, device in enumerate(devices, start=1):
        print(f"      -> ({index}/{len(devices)}) Scan de {device['ip']} ({device['hostname']})...")
        device['open_ports'] = scan_ports(device['ip'])

        # On enrichit chaque port détecté avec son niveau de risque
        for port_info in device['open_ports']:
            risk_level, risk_explanation = assess_risk(port_info['port'])
            port_info['risk_level'] = risk_level
            port_info['risk_explanation'] = risk_explanation

        print(f"         {len(device['open_ports'])} port(s) ouvert(s) trouvé(s).")
    print()
    return devices


if __name__ == "__main__":
    # Vérifications préalables avant de lancer quoi que ce soit
    if not check_nmap_installed():
        print("[ERREUR] nmap n'est pas installé ou n'est pas accessible dans le PATH.")
        print("Installe-le depuis https://nmap.org/download.html puis réessaie.")
        sys.exit(1)

    if not validate_network_range(NETWORK_RANGE):
        print(f"[ERREUR] '{NETWORK_RANGE}' n'est pas une plage réseau valide.")
        print("Exemple de format attendu : 192.168.1.0/24")
        sys.exit(1)

    results = run_audit(NETWORK_RANGE)

    print("[3/3] Génération du rapport HTML...")
    report_path = generate_html_report(results, NETWORK_RANGE)

    if report_path:
        print(f"      -> Rapport généré : {report_path}\n")
        print("Audit terminé. Ouvre le fichier rapport_audit.html dans ton navigateur pour voir le résultat.")
    else:
        print("Échec de la génération du rapport.")