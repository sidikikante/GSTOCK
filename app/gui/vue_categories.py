from pathlib import Path
from PyQt6.QtWidgets import QWidget
from PyQt6.uic import loadUi


class VueCategories(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        # Chargement de l'interface graphique vue_categories.ui
        chemin_ui = Path(__file__).resolve().parent / "vue_categories.ui"

        if chemin_ui.exists():
            loadUi(str(chemin_ui), self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        self.initialiser_vue()

    def initialiser_vue(self):
        """Configure les dimensions et le comportement des colonnes."""
        if not hasattr(self, "table_categories"):
            return
        # Définition des largeurs fixes (Index colonne, Largeur px)
        self.table_categories.setColumnWidth(0, 50)  # ID
        self.table_categories.setColumnWidth(1, 215)  # Nom categorie
        self.table_categories.setColumnWidth(2, 135)  # Nbre de produits
        self.table_categories.setColumnWidth(3, 90)  # Actions
        self.table_categories.setColumnWidth(4, 200)  # Saisie par l'utilisateur
        self.table_categories.setColumnWidth(5, 60)  # Saisie le

        
        # Étirer la dernière colonne pour occuper tout l'espace restant
        header = self.table_categories.horizontalHeader()
        header.setStretchLastSection(True)
        