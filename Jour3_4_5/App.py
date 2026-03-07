# ------------------------------------------------------------
# App.py
# ------------------------------------------------------------
# Point d'entrée de l'application.
# Il sert uniquement à lancer l'interface graphique.
# ------------------------------------------------------------

from Affichage import Affichage  # On importe l'interface Tkinter

# On crée une instance de l'interface
app = Affichage()

# On lance la fenêtre Tkinter
app.run()
