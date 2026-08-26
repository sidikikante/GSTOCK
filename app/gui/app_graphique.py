from pathlib import Path
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.uic import loadUi

from .vue_categories import VueCategories
from .vue_produits import VueProduits


class MenuPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()

        chemin_ui = Path(__file__).resolve().parent / "app_graphique.ui"
        if chemin_ui.exists():
            loadUi(str(chemin_ui), self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        self.init_vues()
        self.connecter_menu()

    def init_vues(self):
        """Instancie et intègre les sous-vues dans le QStackedWidget."""
        if hasattr(self, "stackedWidget_menu"):
            # Vue Catalogue Produits
            self.vue_produits = VueProduits(parent=self)
            self.stackedWidget_menu.addWidget(self.vue_produits)

            # Vue Gestion Catégories
            self.vue_categories = VueCategories(parent=self)
            self.stackedWidget_menu.addWidget(self.vue_categories)

    def connecter_menu(self):
        """Associe les boutons du menu latéral aux pages correspondantes."""
        if hasattr(self, "btn_menu_dashboard"):
            self.btn_menu_dashboard.clicked.connect(self.afficher_dashboard)

        if hasattr(self, "btn_menu_produits"):
            self.btn_menu_produits.clicked.connect(self.afficher_produits)

        if hasattr(self, "btn_menu_categories"):
            self.btn_menu_categories.clicked.connect(self.afficher_categories)

    def afficher_dashboard(self):
        if hasattr(self, "stackedWidget_menu") and hasattr(self, "page_dashboard"):
            self.stackedWidget_menu.setCurrentWidget(self.page_dashboard)
            if hasattr(self, "titre_action"):
                self.titre_action.setText("📊 TABLEAU DE BORD")

    def afficher_produits(self):
        if hasattr(self, "stackedWidget_menu") and hasattr(self, "vue_produits"):
            self.stackedWidget_menu.setCurrentWidget(self.vue_produits)
            if hasattr(self, "titre_action"):
                self.titre_action.setText("📦 GESTION DES PRODUITS")

    def afficher_categories(self):
        if hasattr(self, "stackedWidget_menu") and hasattr(self, "vue_categories"):
            self.stackedWidget_menu.setCurrentWidget(self.vue_categories)
            if hasattr(self, "titre_action"):
                self.titre_action.setText("🏷️ GESTION DES CATÉGORIES")


def lancer_l_interface():
    app = QApplication(sys.argv)

    chemin_qss = Path(__file__).resolve().parent / "style_nyc.qss"
    if chemin_qss.exists():
        app.setStyleSheet(chemin_qss.read_text(encoding="utf-8"))

    fenetre = MenuPrincipal()
    fenetre.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    lancer_l_interface()