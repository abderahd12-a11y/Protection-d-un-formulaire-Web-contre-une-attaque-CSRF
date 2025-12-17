from flask import Flask, request, render_template, session, redirect
import secrets
import os

app = Flask(__name__)

# ⚙️ Clé secrète obligatoire pour utiliser les sessions
# (en production : utilisez une variable d'environnement)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret")


# 🔐 Génération d’un token CSRF unique
def generate_csrf_token():
    token = secrets.token_hex(16)  # token aléatoire
    session["csrf_token"] = token  # on le stocke côté serveur (session Flask)
    return token


# 🏠 Page principale : afficher le formulaire avec un token neuf
@app.route("/")
def index():
    token = generate_csrf_token()
    return render_template("form.html", csrf_token=token)


# 📩 Route de soumission du formulaire
@app.route("/submit", methods=["POST"])
def submit():
    form_token = request.form.get("csrf_token")
    session_token = session.get("csrf_token")

    # Vérification du token
    if not form_token or form_token != session_token:
        return "Erreur CSRF — requête invalide.", 403

    # Lecture du message si le CSRF est valide
    message = request.form.get("message")
    return f" Requête acceptée. Message reçu : {message}"

if __name__ == "__main__":
    app.run(debug=True)