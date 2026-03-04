# SuperficiePlateforme.py
# ------------------------------------------------------------
# Ce script se connecte à la base 'laplateforme',
# calcule la superficie totale de tous les étages
# puis affiche : "La superficie de La Plateforme est de X m2"
# ------------------------------------------------------------

import mysql.connector

# Connexion à la base de données
db = mysql.connector.connect(
    host="localhost",
    user="Guillaume",
    password="SynLaW69i47vbd!?",
    database="laplateforme"
)

cursor = db.cursor()

# Requête SQL : calculer la somme des superficies
cursor.execute("SELECT SUM(superficie) FROM etage")

# fetchone() renvoie un tuple, par exemple : (235,)
result = cursor.fetchone()

# On récupère la valeur dans le tuple avec [0]
superficie_totale = result[0]

# Affichage demandé dans l'énoncé
print(f"La superficie de La Plateforme est de {superficie_totale} m2")

cursor.close()
db.close()
