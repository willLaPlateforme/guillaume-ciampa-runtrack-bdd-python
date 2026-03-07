# ------------------------------------------------------------
# Affichage.py
# ------------------------------------------------------------
# Interface Tkinter :
# - tableau
# - recherche
# - formulaire
# - boutons
# - remplissage automatique
# ------------------------------------------------------------

import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from Database import Database


class Affichage:
    def __init__(self):
        # --------------------------------------------------------
        # FENÊTRE PRINCIPALE
        # --------------------------------------------------------
        self.root = tk.Tk()
        self.root.title("Gestion des stocks")
        self.root.geometry("1000x700")

        # Connexion à la base
        self.db = Database()

        # --------------------------------------------------------
        # TITRE
        # --------------------------------------------------------
        self.titre = tk.Label(
            self.root,
            text="Tableau de bord : Gestion des stocks disponible",
            font=("Gigi", 23, "bold")
        )
        self.titre.pack(pady=20)

        # --------------------------------------------------------
        # BARRE DE RECHERCHE
        # --------------------------------------------------------
        self.cadre_recherche = tk.Frame(self.root)
        self.cadre_recherche.pack(pady=10)

        tk.Label(self.cadre_recherche, text="Rechercher :").pack(side="left", padx=5)

        self.entry_recherche = tk.Entry(self.cadre_recherche, width=40)
        self.entry_recherche.pack(side="left", padx=5)

        self.bouton_rechercher = tk.Button(
            self.cadre_recherche,
            text="Valider",
            width=10,
            command=self.rechercher
        )
        self.bouton_rechercher.pack(side="left", padx=5)

        # --------------------------------------------------------
        # TABLEAU DES PRODUITS
        # --------------------------------------------------------
        self.colonnes = ("ID", "Nom", "Description", "Prix", "Quantité", "Catégorie", "ID Catégorie")

        self.tableau = ttk.Treeview(self.root, columns=self.colonnes, show="headings")

        for col in self.colonnes:
            self.tableau.heading(col, text=col)
            self.tableau.column(col, width=150)

        self.tableau.pack(pady=20)

        # Charger les produits AVANT d'attacher le bind
        self.charger_produits()

        # Effacer toute sélection automatique (sinon bug)
        self.tableau.selection_clear()

        # Maintenant on attache le bind
        self.tableau.bind("<<TreeviewSelect>>", self.remplir_champs)

        # --------------------------------------------------------
        # BOUTONS
        # --------------------------------------------------------
        self.cadre_boutons = tk.Frame(self.root)
        self.cadre_boutons.pack(pady=10)

        self.bouton_ajouter = tk.Button(self.cadre_boutons, text="Ajouter", width=15, command=self.ajouter)
        self.bouton_ajouter.grid(row=0, column=0, padx=10)

        self.bouton_modifier = tk.Button(self.cadre_boutons, text="Modifier", width=15, command=self.modifier)
        self.bouton_modifier.grid(row=0, column=1, padx=10)

        self.bouton_supprimer = tk.Button(self.cadre_boutons, text="Supprimer", width=15, command=self.supprimer)
        self.bouton_supprimer.grid(row=0, column=2, padx=10)

        # --------------------------------------------------------
        # FORMULAIRE
        # --------------------------------------------------------
        self.label_ajout = tk.Label(self.root, text="Ajouter un produit", font=("Gigi", 16, "bold"))
        self.label_ajout.pack(pady=10)

        self.cadre_champs = tk.Frame(self.root)
        self.cadre_champs.pack(pady=5)

        tk.Label(self.cadre_champs, text="Nom:").grid(row=0, column=0, sticky="e", padx=5, pady=2)
        self.entry_nom = tk.Entry(self.cadre_champs, width=40)
        self.entry_nom.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(self.cadre_champs, text="Description:").grid(row=1, column=0, sticky="e", padx=5, pady=2)
        self.entry_description = tk.Entry(self.cadre_champs, width=40)
        self.entry_description.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(self.cadre_champs, text="Prix:").grid(row=2, column=0, sticky="e", padx=5, pady=2)
        self.entry_prix = tk.Entry(self.cadre_champs, width=40)
        self.entry_prix.grid(row=2, column=1, padx=5, pady=2)

        tk.Label(self.cadre_champs, text="Quantité:").grid(row=3, column=0, sticky="e", padx=5, pady=2)
        self.entry_quantite = tk.Entry(self.cadre_champs, width=40)
        self.entry_quantite.grid(row=3, column=1, padx=5, pady=2)

        tk.Label(self.cadre_champs, text="Catégorie (ID):").grid(row=4, column=0, sticky="e", padx=5, pady=2)
        self.entry_categorie = tk.Entry(self.cadre_champs, width=40)
        self.entry_categorie.grid(row=4, column=1, padx=5, pady=2)

        self.bouton_enregistrer = tk.Button(self.root, text="Enregistrer", width=20, command=self.ajouter)
        self.bouton_enregistrer.pack(pady=10)

    # ------------------------------------------------------------
    # CHARGER LES PRODUITS
    # ------------------------------------------------------------
    def charger_produits(self):
        self.tableau.delete(*self.tableau.get_children())
        produits = self.db.get_all_products()
        for row in produits:
            self.tableau.insert("", "end", values=row)

    # ------------------------------------------------------------
    # REMPLIR LES CHAMPS AUTOMATIQUEMENT
    # ------------------------------------------------------------
    def remplir_champs(self, event):
        selection = self.tableau.selection()
        if not selection:
            return

        item = self.tableau.item(selection)
        valeurs = item["values"]

        self.entry_nom.delete(0, tk.END)
        self.entry_nom.insert(0, valeurs[1])

        self.entry_description.delete(0, tk.END)
        self.entry_description.insert(0, valeurs[2])

        self.entry_prix.delete(0, tk.END)
        self.entry_prix.insert(0, valeurs[3])

        self.entry_quantite.delete(0, tk.END)
        self.entry_quantite.insert(0, valeurs[4])

        self.entry_categorie.delete(0, tk.END)
        self.entry_categorie.insert(0, valeurs[6])

    # ------------------------------------------------------------
    # AJOUTER
    # ------------------------------------------------------------
    def ajouter(self):
        nom = self.entry_nom.get()
        desc = self.entry_description.get()
        prix = self.entry_prix.get()
        qte = self.entry_quantite.get()
        cat = self.entry_categorie.get()

        if not nom or not prix or not qte or not cat:
            messagebox.showerror("Erreur", "Les champs Nom, Prix, Quantité et Catégorie sont obligatoires.")
            return

        try:
            prix = float(prix)
            qte = int(qte)
            cat = int(cat)
        except ValueError:
            messagebox.showerror("Erreur", "Prix, Quantité et Catégorie doivent être des nombres.")
            return

        self.db.add_product(nom, desc, prix, qte, cat)
        self.charger_produits()

    # ------------------------------------------------------------
    # MODIFIER
    # ------------------------------------------------------------
    def modifier(self):
        selection = self.tableau.selection()
        if not selection:
            messagebox.showerror("Erreur", "Sélectionne un produit à modifier.")
            return

        item = self.tableau.item(selection)
        product_id = item["values"][0]

        nom = self.entry_nom.get()
        desc = self.entry_description.get()
        prix = self.entry_prix.get()
        qte = self.entry_quantite.get()
        cat = self.entry_categorie.get()

        try:
            prix = float(prix)
            qte = int(qte)
            cat = int(cat)
        except ValueError:
            messagebox.showerror("Erreur", "Prix, Quantité et Catégorie doivent être des nombres.")
            return

        self.db.update_product(product_id, nom, desc, prix, qte, cat)
        self.charger_produits()

    # ------------------------------------------------------------
    # SUPPRIMER
    # ------------------------------------------------------------
    def supprimer(self):
        selection = self.tableau.selection()
        if not selection:
            messagebox.showerror("Erreur", "Sélectionne un produit à supprimer.")
            return

        item = self.tableau.item(selection)
        product_id = item["values"][0]

        self.db.delete_product(product_id)
        self.charger_produits()

    # ------------------------------------------------------------
    # RECHERCHER (CORRIGÉ)
    # ------------------------------------------------------------
    def rechercher(self):
        recherche = self.entry_recherche.get().lower()

        # Si c'est un nombre → recherche EXCLUSIVE par ID
        if recherche.isdigit():
            for item in self.tableau.get_children():
                valeurs = self.tableau.item(item, "values")
                if str(valeurs[0]) == recherche:  # valeurs[0] = ID
                    self.tableau.selection_set(item)
                    self.tableau.see(item)
                    self.remplir_champs(None)
                    return
            return  # Aucun ID trouvé → on ne fait rien

        # Sinon → recherche texte
        for item in self.tableau.get_children():
            valeurs = self.tableau.item(item, "values")
            if any(recherche in str(val).lower() for val in valeurs):
                self.tableau.selection_set(item)
                self.tableau.see(item)
                self.remplir_champs(None)
                return

    # ------------------------------------------------------------
    # LANCEMENT
    # ------------------------------------------------------------
    def run(self):
        self.root.mainloop()
