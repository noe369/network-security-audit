"""
report_generator.py
Génère un rapport HTML lisible à partir des résultats du scan réseau,
en utilisant Jinja2 pour remplir un template.
"""

from datetime import datetime
from jinja2 import Environment, FileSystemLoader


def generate_html_report(devices, network_range, output_path='rapport_audit.html'):
    """
    Génère un rapport HTML à partir des résultats du scan.

    Args:
        devices (list[dict]): liste des appareils avec leurs ports (sortie de main.run_audit)
        network_range (str): la plage réseau scannée, pour affichage dans le rapport
        output_path (str): chemin du fichier HTML à générer

    Returns:
        str: le chemin du fichier généré
    """
    # On charge le dossier "templates" comme source de templates Jinja2
    env = Environment(loader=FileSystemLoader('templates'))
    template = env.get_template('report_template.html')

    # Calcul du total de ports ouverts, tous appareils confondus
    total_open_ports = sum(len(device['open_ports']) for device in devices)

    # On "rend" le template : Jinja2 remplace les {{ }} et {% %} par les vraies données
    html_content = template.render(
        devices=devices,
        network_range=network_range,
        scan_date=datetime.now().strftime('%d/%m/%Y à %H:%M'),
        total_open_ports=total_open_ports
    )

    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
    except IOError as e:
        print(f"[ERREUR] Impossible d'écrire le rapport : {e}")
        return None

    return output_path