import mysql.connector

# ------------------------------------------------------------
# Connexion à la base de données 'laplateforme'
# ------------------------------------------------------------
db = mysql.connector.connect(
    host="localhost",        # Adresse du serveur MySQL
    user="Guillaume",        # Nom d'utilisateur MySQL
    password="SynLaW69i47vbd!?",  # Mot de passe MySQL
    database="laplateforme"  # Base de données utilisée
)

# ------------------------------------------------------------
# Création d'un curseur pour exécuter les requêtes SQL
# ------------------------------------------------------------
cursor = db.cursor()

# ------------------------------------------------------------
# Requête SQL : calculer la somme des capacités des salles
# SUM(capacite) additionne toutes les valeurs de la colonne
# ------------------------------------------------------------
cursor.execute("SELECT SUM(capacite) FROM salle")

# ------------------------------------------------------------
# fetchone() récupère la première ligne du résultat
# Le résultat arrive sous forme de tuple, ex : (244,)
# ------------------------------------------------------------
result = cursor.fetchone()

# ------------------------------------------------------------
# On extrait la valeur du tuple avec [0]
# Ici, capacite_totale contient juste le nombre (ex : 244)
# ------------------------------------------------------------
capacite_totale = result[0]

# ------------------------------------------------------------
# Affichage du résultat demandé dans l'énoncé
# ------------------------------------------------------------
print(f"La capacité de toutes les salles est de : {capacite_totale} m2")

# ------------------------------------------------------------
# Fermeture du curseur et de la connexion à la base
# ------------------------------------------------------------
cursor.close()
db.close()
