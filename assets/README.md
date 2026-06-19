# Audit de Sécurité Réseau Local

Script Python qui scanne un réseau local, identifie les appareils connectés, détecte leurs ports ouverts, évalue un niveau de risque basique par service exposé, et génère un rapport HTML clair et visuel.

Projet réalisé dans le cadre de ma reconversion vers la cybersécurité (formation Technicien Informatique en alternance, objectif SOC Analyst).

---

## ⚠️ Avertissement légal et éthique

**Ce script ne doit être utilisé QUE sur un réseau dont vous êtes propriétaire, ou pour lequel vous avez une autorisation explicite.**

En France, scanner un réseau sans autorisation peut constituer une infraction pénale au titre de l'article 323-1 du Code pénal (accès ou maintien frauduleux dans un système de traitement automatisé de données), même sans intention malveillante.

Ce projet a été développé et testé exclusivement sur mon propre réseau domestique, à des fins d'apprentissage et de démonstration de compétences techniques.

---

## Aperçu

![Aperçu du rapport généré](assets/rapport_demo.png)

*Rapport généré à partir de données de démonstration fictives (voir `generate_demo_report.py`) — aucune donnée réelle de réseau personnel n'est exposée dans ce dépôt.*

---

## Fonctionnalités

- **Découverte d'appareils** : identifie tous les hôtes actifs sur le réseau local (IP, nom d'hôte, adresse MAC, fabricant)
- **Scan de ports** : détecte les ports ouverts sur chaque appareil, avec identification du service et de sa version quand disponible
- **Analyse de risque basique** : associe un niveau de risque (low/medium/high) à certains ports connus pour être sensibles (SMB, RDP, Telnet, FTP non chiffré...)
- **Rapport HTML** : génère un rapport visuel, lisible, avec résumé global et détail par appareil
- **Gestion d'erreurs** : vérifie la présence de nmap et la validité du format réseau avant de lancer le scan
- **Mode démo** : génère un rapport à partir de données fictives, sans avoir besoin de nmap ni d'un vrai réseau

---

## Stack technique

| Outil | Rôle |
|---|---|
| Python 3.11 | Langage principal |
| [nmap](https://nmap.org/) | Moteur de scan réseau (découverte d'hôtes, scan de ports, détection de services) |
| [python-nmap](https://pypi.org/project/python-nmap/) | Wrapper Python autour de nmap |
| [Jinja2](https://jinja.palletsprojects.com/) | Moteur de templates pour la génération du rapport HTML |

---

## Installation

### Prérequis

- Python 3.10+
- [nmap](https://nmap.org/download.html) installé et accessible dans le PATH système
  - Sur Windows : pense à installer **Npcap** lors de l'installation de nmap (proposé automatiquement)

### Étapes

\`\`\`bash
# Cloner le dépôt
git clone https://github.com/noe369/network-security-audit.git
cd network-security-audit

# Créer et activer un environnement virtuel
python -m venv venv

# Windows
venv\\Scripts\\activate
# macOS / Linux
source venv/bin/activate

# Installer les dépendances
pip install -r requirements.txt
\`\`\`

---

## Utilisation

### 1. Configurer la plage réseau à scanner

Ouvre `main.py` et modifie la variable `NETWORK_RANGE` avec la plage de **ton propre réseau local** (trouvable via `ipconfig` sur Windows ou `ip a` sur Linux/macOS) :

\`\`\`python
NETWORK_RANGE = "192.168.1.0/24"
\`\`\`

### 2. Lancer l'audit

\`\`\`bash
python main.py
\`\`\`

Le script va :
1. Découvrir les appareils actifs sur le réseau
2. Scanner les ports ouverts (1-1024) de chaque appareil détecté
3. Évaluer le risque de chaque port ouvert
4. Générer `rapport_audit.html`

⏱️ Le scan complet peut prendre quelques minutes selon le nombre d'appareils sur le réseau.

### 3. Consulter le rapport

Ouvre le fichier `rapport_audit.html` généré dans ton navigateur.

### Mode démo (sans nmap ni vrai réseau)

Pour voir un exemple de rapport sans rien scanner :

\`\`\`bash
python generate_demo_report.py
\`\`\`

Génère `rapport_demo.html` à partir de données fictives.

---

## Structure du projet

\`\`\`
network-security-audit/
├── scanner.py                  # Découverte d'hôtes, scan de ports, évaluation de risque
├── report_generator.py         # Génération du rapport HTML via Jinja2
├── main.py                     # Point d'entrée, orchestration du scan complet
├── generate_demo_report.py     # Génère un rapport à partir de données fictives
├── templates/
│   └── report_template.html    # Template HTML du rapport
├── assets/
│   └── rapport_demo.png        # Capture d'écran pour ce README
├── requirements.txt
└── README.md
\`\`\`

---

## Ce que ce projet démontre

- Utilisation d'un outil de sécurité standard du métier (nmap) au-delà de la ligne de commande, en l'intégrant dans un programme Python
- Compréhension des concepts réseau de base : plages CIDR, découverte d'hôtes, scan de ports, services et protocoles
- Capacité à structurer un projet Python (séparation des responsabilités entre scan, génération de rapport et orchestration)
- Gestion d'erreurs défensive (vérification des prérequis système, validation des entrées)
- Sensibilisation aux enjeux légaux et éthiques du scan réseau
- Capacité à produire un livrable visuel et professionnel (rapport HTML), une compétence utile pour la communication de résultats d'audit

---

## Limites connues et améliorations possibles

- Scan limité aux ports 1-1024 par défaut (les ports au-delà ne sont pas couverts)
- Base de connaissances des niveaux de risque volontairement simplifiée et non exhaustive (un usage professionnel s'appuierait sur une base CVE à jour)
- Pas de détection d'OS (`-O` dans nmap, nécessite des privilèges élevés et n'a pas été implémenté ici)
- Export PDF non implémenté (HTML uniquement pour l'instant)
- Scans séquentiels (un appareil après l'autre) plutôt que parallélisés, ce qui ralentit l'exécution sur de grands réseaux

---

## Auteur

Noé B. — en reconversion vers la cybersécurité (objectif SOC Analyst)
https://github.com/noe369