# 🛡️ TP Flask — Formulaire sécurisé contre les attaques CSRF

Ce projet est un petit **TP pratique avec Flask** montrant comment protéger un formulaire contre une attaque **CSRF (Cross‑Site Request Forgery)**, tout en affichant une jolie interface type *dashboard* en HTML + CSS.

---

## 🚀 Fonctionnalités

- ✅ Génération d’un **token CSRF unique** à chaque session utilisateur  
- ✅ Vérification côté serveur des requêtes POST  
- ✅ Affichage d’un message validé uniquement si le token est correct  
- ✅ Interface HTML stylisée avec **CSS responsive et sobre**  
- ✅ Aucun framework externe (solution Flask pure)

---

## 🧱 Structure du projet
tp_csrf/
│
├── app.py # Application Flask principale
│
├── templates/
│ └── form.html # Formulaire HTML avec champ CSRF caché
│
└── static/
└── style.css # Feuille de style du dashboard

text


---



### 2️⃣ Créer un environnement virtuel
#### Sous **Windows PowerShell**
```powershell
python -m venv venv
venv\Scripts\Activate
Sous macOS / Linux
Bash

python3 -m venv venv
source venv/bin/activate
3️⃣ Installer Flask
Bash

pip install flask
▶️ Lancer le serveur
Toujours dans le même terminal :

Bash

python app.py
Tu verras s’afficher quelque chose comme :

text

 * Running on http://127.0.0.1:5000
 * Debug mode: on
