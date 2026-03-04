# RécupérationDonnées.py
# ------------------------------------------------------------
# Ce script se connecte à la base de données 'laplateforme',
# récupère uniquement les noms et les capacités de la table 'salle',
# puis affiche le résultat en console sous forme de tuples,
# comme demandé dans l'énoncé du Job 4.
# ------------------------------------------------------------

import mysql.connector

# Connexion à la base MySQL
db = mysql.connector.connect(
    host="localhost",        # Adresse du serveur MySQL
    user="Guillaume",        # Nom d'utilisateur MySQL
    password="SynLaW69i47vbd!?",  # Mot de passe MySQL
    database="laplateforme"  # Base de données à utiliser
)

# Création d'un curseur pour exécuter les requêtes SQL
cursor = db.cursor()

# Requête demandée : récupérer uniquement les colonnes 'nom' et 'capacite'
cursor.execute("SELECT nom, capacite FROM salle")

# Récupération de toutes les lignes sous forme de liste de tuples
results = cursor.fetchall()

# Affichage de chaque tuple (nom, capacité)
for row in results:
    print(row)

# Fermeture du curseur et de la connexion à la base
cursor.close()
db.close()
