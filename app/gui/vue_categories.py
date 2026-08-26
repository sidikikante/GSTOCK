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
        """Initialisation des signaux et configuration du tableau."""
        pass