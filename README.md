# SCHOOL MANAGEMENT APP

Une application de gestion scolaire simple en Python, permettant de gérer les étudiants, les enseignants, les cours et les classes. Ce projet est conçu pour servir de base à un système de gestion pour établissements scolaires.

## Fonctionnalités

- Gestion des étudiants (ajout, modification, suppression, consultation)
- Gestion des enseignants
- Gestion des cours
- Gestion des classes
- Interface graphique (Tcl/Tk) avec thèmes clair et sombre
- Base de données SQLite pour la persistance des données

## Structure du projet

```
SCHOOL/
│
├── azure.tcl                # Fichier de configuration de thème
├── course.py                # Gestion des cours
├── home.py                  # Page d'accueil ou interface principale
├── klas.py                  # Gestion des classes
├── logo.jpg                 # Logo de l'application
├── main.py                  # Point d'entrée principal de l'application
├── student.py               # Gestion des étudiants
├── Superuser.py             # Gestion des super-utilisateurs/admins
├── teacher.py               # Gestion des enseignants
├── teachers.db              # Base de données SQLite des enseignants
├── test.py                  # Fichier de tests
└── theme/
    ├── dark/
    │   └── ...              # Ressources graphiques pour le thème sombre
    ├── dark.tcl             # Fichier de configuration du thème sombre
    ├── light/
    │   └── ...              # Ressources graphiques pour le thème clair
    └── light.tcl            # Fichier de configuration du thème clair
```

## Prérequis

- Python 3.x
- Bibliothèques standards : sqlite3, tkinter

## Installation

1. Clone le dépôt :
   ```bash
   git clone https://github.com/carlbredly/SCHOOL-MANAGEMENT_APP.git
   cd SCHOOL-MANAGEMENT_APP/SCHOOL
   ```

2. (Optionnel) Crée un environnement virtuel :
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows : venv\Scripts\activate
   ```

3. Installe les dépendances (si tu ajoutes un requirements.txt) :
   ```bash
   pip install -r requirements.txt
   ```

## Utilisation

Lance l'application principale :
```bash
python main.py
```

L'interface graphique s'ouvrira et tu pourras naviguer entre les différentes fonctionnalités (gestion des étudiants, enseignants, cours, etc.).

## Personnalisation des thèmes

Les thèmes clair et sombre sont disponibles dans le dossier `theme/`. Tu peux modifier les fichiers `.tcl` ou remplacer les images pour personnaliser l'apparence de l'application.

## Base de données

Le projet utilise SQLite pour stocker les informations des enseignants (`teachers.db`). Les autres entités peuvent également utiliser des fichiers SQLite ou d'autres méthodes de persistance selon l'implémentation.

## Contribution

Les contributions sont les bienvenues ! N'hésite pas à ouvrir une issue ou une pull request pour proposer des améliorations ou corriger des bugs.

## Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](./LICENSE) pour plus d'informations.
