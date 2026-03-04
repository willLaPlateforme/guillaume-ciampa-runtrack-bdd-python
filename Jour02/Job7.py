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


cursor.execute("")

result = cursor.fetchone()



print(f"")


cursor.close()
db.close()
