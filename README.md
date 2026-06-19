# Audit de Securite Reseau Local

Script Python qui scanne un reseau local, identifie les appareils connectes, detecte leurs ports ouverts, evalue un niveau de risque basique par service expose, et genere un rapport HTML clair et visuel.

Projet realise dans le cadre de ma reconversion vers la cybersecurite (formation Technicien Informatique en alternance, objectif SOC Analyst).

---

## Avertissement legal et ethique

**Ce script ne doit etre utilise QUE sur un reseau dont vous etes proprietaire, ou pour lequel vous avez une autorisation explicite.**

En France, scanner un reseau sans autorisation peut constituer une infraction penale au titre de l'article 323-1 du Code penal (acces ou maintien frauduleux dans un systeme de traitement automatise de donnees), meme sans intention malveillante.

Ce projet a ete developpe et teste exclusivement sur mon propre reseau domestique, a des fins d'apprentissage et de demonstration de competences techniques.

---

## Apercu

![Apercu du rapport genere](assets/rapport_demo.png)

*Rapport genere a partir de donnees de demonstration fictives (voir generate_demo_report.py) - aucune donnee reelle de reseau personnel n'est exposee dans ce depot.*

---

## Fonctionnalites

- **Decouverte d'appareils** : identifie tous les hotes actifs sur le reseau local (IP, nom d'hote, adresse MAC, fabricant)
- **Scan de ports** : detecte les ports ouverts sur chaque appareil, avec identification du service et de sa version quand disponible
- **Analyse de risque basique** : associe un niveau de risque (low/medium/high) a certains ports connus pour etre sensibles (SMB, RDP, Telnet, FTP non chiffre...)
- **Rapport HTML** : genere un rapport visuel, lisible, avec resume global et detail par appareil
- **Gestion d'erreurs** : verifie la presence de nmap et la validite du format reseau avant de lancer le scan
- **Mode demo** : genere un rapport a partir de donnees fictives, sans avoir besoin de nmap ni d'un vrai reseau

---

## Stack technique

| Outil | Role |
|---|---|
| Python 3.11 | Langage principal |
| nmap | Moteur de scan reseau (decouverte d'hotes, scan de ports, detection de services) |
| python-nmap | Wrapper Python autour de nmap |
| Jinja2 | Moteur de templates pour la generation du rapport HTML |

---

## Installation

### Prerequis

- Python 3.10+
- nmap installe et accessible dans le PATH systeme (https://nmap.org/download.html)
  - Sur Windows : pense a installer Npcap lors de l'installation de nmap (propose automatiquement)

### Etapes

\`\`\`bash
git clone https://github.com/noe369/network-security-audit.git
cd network-security-audit

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
\`\`\`

---

## Utilisation

### 1. Configurer la plage reseau a scanner

Ouvre main.py et modifie la variable NETWORK_RANGE avec la plage de ton propre reseau local (trouvable via ipconfig sur Windows ou ip a sur Linux/macOS) :

\`\`\`python
NETWORK_RANGE = "192.168.1.0/24"
\`\`\`

### 2. Lancer l'audit

\`\`\`bash
python main.py
\`\`\`

Le script va :
1. Decouvrir les appareils actifs sur le reseau
2. Scanner les ports ouverts (1-1024) de chaque appareil detecte
3. Evaluer le risque de chaque port ouvert
4. Generer rapport_audit.html

Le scan complet peut prendre quelques minutes selon le nombre d'appareils sur le reseau.

### 3. Consulter le rapport

Ouvre le fichier rapport_audit.html genere dans ton navigateur.

### Mode demo (sans nmap ni vrai reseau)

Pour voir un exemple de rapport sans rien scanner :

\`\`\`bash
python generate_demo_report.py
\`\`\`

Genere rapport_demo.html a partir de donnees fictives.

---

## Structure du projet

\`\`\`
network-security-audit/
- scanner.py                  : Decouverte d'hotes, scan de ports, evaluation de risque
- report_generator.py         : Generation du rapport HTML via Jinja2
- main.py                     : Point d'entree, orchestration du scan complet
- generate_demo_report.py     : Genere un rapport a partir de donnees fictives
- templates/report_template.html : Template HTML du rapport
- assets/rapport_demo.png     : Capture d'ecran pour ce README
- requirements.txt
- README.md
\`\`\`

---

## Ce que ce projet demontre

- Utilisation d'un outil de securite standard du metier (nmap) au-dela de la ligne de commande, en l'integrant dans un programme Python
- Comprehension des concepts reseau de base : plages CIDR, decouverte d'hotes, scan de ports, services et protocoles
- Capacite a structurer un projet Python (separation des responsabilites entre scan, generation de rapport et orchestration)
- Gestion d'erreurs defensive (verification des prerequis systeme, validation des entrees)
- Sensibilisation aux enjeux legaux et ethiques du scan reseau
- Capacite a produire un livrable visuel et professionnel (rapport HTML), une competence utile pour la communication de resultats d'audit

---

## Limites connues et ameliorations possibles

- Scan limite aux ports 1-1024 par defaut (les ports au-dela ne sont pas couverts)
- Base de connaissances des niveaux de risque volontairement simplifiee et non exhaustive (un usage professionnel s'appuierait sur une base CVE a jour)
- Pas de detection d'OS (necessite des privileges eleves et n'a pas ete implemente ici)
- Export PDF non implemente (HTML uniquement pour l'instant)
- Scans sequentiels (un appareil apres l'autre) plutot que paralleles, ce qui ralentit l'execution sur de grands reseaux

---

## Auteur

Noe B. - en reconversion vers la cybersecurite (objectif SOC Analyst)
