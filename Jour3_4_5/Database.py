# ------------------------------------------------------------
# Database.py
# ------------------------------------------------------------
# Ce fichier gère toutes les interactions avec MySQL :
# - connexion
# - récupération des produits
# - ajout
# - modification
# - suppression
# ------------------------------------------------------------

import mysql.connector

class Database:
    def __init__(self):
        # Informations de connexion MySQL
        self.host = "localhost"
        self.user = ""
        self.password = ""   # Le mot de passe MySQL
        self.database = "store"              # Nom de la base

    # --------------------------------------------------------
    # Connexion MySQL
    # --------------------------------------------------------
    def connect(self):
        return mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )

    # --------------------------------------------------------
    # Récupérer tous les produits (7 colonnes dans le bon ordre)
    # --------------------------------------------------------
    def get_all_products(self):
        db = self.connect()
        cursor = db.cursor()

        query = """
        SELECT 
            product.id,
            product.name,
            product.description,
            product.price,
            product.quantity,
            category.name AS category_name,
            product.id_category
        FROM product
        JOIN category ON product.id_category = category.id;
        """

        cursor.execute(query)
        results = cursor.fetchall()

        cursor.close()
        db.close()
        return results

    # --------------------------------------------------------
    # Ajouter un produit
    # --------------------------------------------------------
    def add_product(self, name, description, price, quantity, id_category):
        db = self.connect()
        cursor = db.cursor()

        query = """
        INSERT INTO product (name, description, price, quantity, id_category)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, (name, description, price, quantity, id_category))
        db.commit()

        cursor.close()
        db.close()

    # --------------------------------------------------------
    # Modifier un produit
    # --------------------------------------------------------
    def update_product(self, product_id, name, description, price, quantity, id_category):
        db = self.connect()
        cursor = db.cursor()

        query = """
        UPDATE product
        SET name=%s, description=%s, price=%s, quantity=%s, id_category=%s
        WHERE id=%s
        """

        cursor.execute(query, (name, description, price, quantity, id_category, product_id))
        db.commit()

        cursor.close()
        db.close()

    # --------------------------------------------------------
    # Supprimer un produit
    # --------------------------------------------------------
    def delete_product(self, product_id):
        db = self.connect()
        cursor = db.cursor()

        query = "DELETE FROM product WHERE id=%s"
        cursor.execute(query, (product_id,))
        db.commit()

        cursor.close()
        db.close()
