# Exploitation Sémantique & API — Gestion Autonome d'un Data Center Privé (Contexte Cameroun)

Ce dépôt contient l'ensemble des livrables de la **Tâche 5 (Exploitation des Connaissances & Interface Programmatique)** d'un projet de recherche appliquée visant à concevoir un système intelligent de gestion des ressources et des pannes d'un Data Center privé en contexte camerounais (architecture inspirée de **CAMTEL Zamengoé** et du **CENADI**).

---

## 🎯 Objectifs du module

1. **Interrogation Sémantique (SPARQL) :** Traduire les **12 questions de compétence (CQ1 à CQ12)** du cahier des charges en requêtes formelles exécutables sur l'ontologie du Data Center (`DataCenter_Cameroun.owl`) enrichie par le raisonneur **Pellet**.
2. **Aide à la décision critique :** Automatiser la détection des pannes thermiques (chaleur ambiante/climatisation), des surcharges applicatives, du respect des accords de niveau de service (**SLA**) et des règles d'**anti-affinité** lors des migrations de machines virtuelles (VM).
3. **Exposition Programmatique (API Python / JSON) :** Fournir un module Python (`api_connaissances.py`) permettant à un programme externe — notamment l'**Ordonnanceur Sémantique** et le modèle formel par **Réseau de Petri (Tâche 6)** — d'interroger la base de connaissances et d'obtenir des réponses normalisées au format **JSON**.

---

## 📁 Structure du dépôt

```text
Livrable_Tache5/
├── DataCenter_Cameroun.owl          # Ontologie source (classes, propriétés, instances Huawei/VM)
├── DataCenter_Cameroun_infere.owl   # Axiomes inférés exportés depuis Protégé via Pellet
├── requetes_datacenter.rq           # Les 12 requêtes SPARQL commentées et validées (CQ1 à CQ12)
├── api_connaissances.py             # Script Python exposant les requêtes sous forme d'API JSON
├── rapport_tache5.tex               # Code source LaTeX complet du rapport technique (prêt pour Overleaf)
└── Captures_Resultats/              # Preuves visuelles d'exécution (CQ1.png à CQ12.png + terminal)
```

---

## 🛠️ Ce qui a été réalisé (Méthodologie & Choix Techniques)

* **Modélisation ancrée dans le contexte camerounais :** Jeu de données calibré sur 5 serveurs physiques (**Huawei FusionServer 2288H V5 et 5288 V5** : `SRV_ZAM_01` à `SRV_ZAM_05`) et 9 machines virtuelles hébergeant des services critiques locaux (**Portail Impôts DGI**, **Core Banking Mobile Money**, **Biométrie**, etc. : `VM_01` à `VM_09`).
* **Raisonnement et compatibilité SPARQL :** Validation de la cohérence logique sous **Protégé Desktop (v5.6.9)** avec **Pellet (v2.2.0)**. Les requêtes ont été optimisées pour **Snap SPARQL (v6.0.0)** et **RDFlib** (utilisation de `OPTIONAL` et `!BOUND()` pour l'exclusion stricte).
* **Logique métier implémentée :**
  * **Gestion thermique & surcharge :** Détection automatique des serveurs dépassant leur seuil critique (39,2 °C > 38,0 °C sur `SRV_ZAM_03` ; 12 400 > 10 000 req/s sur `SRV_ZAM_01`).
  * **Respect de l'anti-affinité :** Exclusion automatique de `SRV_ZAM_02` lors de la migration de `VM_01` car il héberge déjà son réplica `VM_02`.
  * **Gardes de transition (Couplage Réseau de Petri) :** Vérification quantitative des ressources (`vCPU` et `RAM` libres) avant toute autorisation de migration.

---

## 📊 Catalogue des 12 Requêtes SPARQL (`requetes_datacenter.rq`)

| ID | Question de Compétence (Fonction métier) | Résultat sur le jeu de données |
| :--- | :--- | :--- |
| **CQ1** | Quels sont les serveurs disponibles (sains et actifs) ? | `SRV_ZAM_02`, `SRV_ZAM_04` |
| **CQ2** | Quel serveur possède le plus de ressources disponibles ? | `SRV_ZAM_04` (56 vCPU, 256 Go RAM) |
| **CQ3** | Quelles VM sont hébergées sur un serveur donné (`SRV_ZAM_01`) ? | `VM_01`, `VM_03` |
| **CQ4** | Quels serveurs sont en surcharge ou en surchauffe ? | `SRV_ZAM_01` (surcharge), `SRV_ZAM_03` (surchauffe) |
| **CQ5** | Quels serveurs sont actuellement en panne matérielle ? | `0 résultat` (état nominal initial) |
| **CQ6** | Quelles VM sont affectées par une panne ? | `0 résultat` (état nominal initial) |
| **CQ7** | Vers quel serveur migrer `VM_01` (capacité + anti-affinité) ? | `SRV_ZAM_05`, `SRV_ZAM_04` (`SRV_ZAM_02` exclu) |
| **CQ8** | Quel serveur peut accueillir la nouvelle machine `VM_09` ? | `SRV_ZAM_05`, `SRV_ZAM_04`, `SRV_ZAM_02` |
| **CQ9** | Quelles VM doivent être migrées d'urgence après alerte ? | `VM_01`, `VM_03`, `VM_05`, `VM_06` |
| **CQ10** | Quels incidents et alertes se sont produits ? | Liste des instances liées à `declencheAlerte` |
| **CQ11** | La migration de `VM_01` vers `SRV_ZAM_04` respecte-t-elle la capacité ? | `1 résultat` (16 ≤ 56 vCPU ; 64 ≤ 256 Go) |
| **CQ12** | Quels services sont pleinement opérationnels sur des serveurs sains ? | `VM_02`, `VM_04`, `VM_07`, `VM_08` |

---

## 🚀 Guide d'installation et d'utilisation (Pas à pas)

### Prérequis
* **Python 3.8+** avec la bibliothèque `rdflib`
* **Protégé Desktop 5.6+** (avec les plugins **Pellet** et **Snap SPARQL Query** installés pour l'exploration graphique)

### 1. Exécution via l'API Python (Recommandé pour l'intégration)

1. **Cloner le dépôt et accéder au dossier :**
   ```bash
   git clone https://github.com<TON-UTILISATEUR>/<NOM-DU-REPO>.git
   cd <NOM-DU-REPO>/Livrable_Tache5
   ```

2. **Installer la dépendance `rdflib` :**
   ```bash
   pip install rdflib
   # Sous Kali Linux / Debian récent :
   # pip install rdflib --break-system-packages
   ```

3. **Lancer le module d'interrogation :**
   ```bash
   python3 api_connaissances.py
   ```

**Exemple de sortie JSON retournée :**
```json
=== API 1 : Serveurs disponibles ===
[
  {
    "serveur": "SRV_ZAM_02",
    "modele": "Huawei 2288H V5",
    "vcpuLibre": "44",
    "ramLibre": "176"
  },
  {
    "serveur": "SRV_ZAM_04",
    "modele": "Huawei 5288 V5",
    "vcpuLibre": "56",
    "ramLibre": "256"
  }
]
```

### 2. Utilisation en tant que bibliothèque dans un autre module (ex. Réseau de Petri)
Les membres du groupe peuvent importer directement les fonctions dans leur code Python :
```python
import json
from api_connaissances import api_serveurs_disponibles, api_candidats_migration_vm01

serveurs = json.loads(api_serveurs_disponibles())
cibles_migration = json.loads(api_candidats_migration_vm01())
```

### 3. Exécution graphique sous Protégé Desktop
1. Ouvrir `DataCenter_Cameroun.owl` dans **Protégé Desktop**.
2. Démarrer le raisonneur : **`Reasoner` > `Pellet`**, puis **`Reasoner` > `Start reasoner`** (`Ctrl + R`).
3. Ouvrir l'onglet **`Window` > `Tabs` > `Snap SPARQL Query`**.
4. Copier n'importe quelle requête depuis `requetes_datacenter.rq` (en conservant la ligne `PREFIX dc: <http://semanticweb.org>`) et cliquer sur **`Execute`**.

### 4. Génération du rapport PDF (Overleaf)
1. Importer le fichier `rapport_tache5.tex` ainsi que le dossier `Captures_Resultats/` dans un projet **Overleaf**.
2. Décommenter les lignes `\includegraphics[width=0.92\textwidth]{Captures_Resultats/...}` dans la macro `\emplacementCapture` et compiler avec **pdfLaTeX**.
