from pathlib import Path
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QVBoxLayout
from PyQt6.uic import loadUi

# 1. Import de votre contrôleur de catégories
from app.gui.vue_categories import VueCategories
from app.gui.vue_produits import VueProduits

class MenuPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()

        # Chargement du fichier UI principal
        chemin_ui = Path(__file__).resolve().parent / "app_graphique.ui"
        if chemin_ui.exists():
            loadUi(str(chemin_ui), self)
        else:
            print(f"[Erreur] Interface introuvable : {chemin_ui}")

        # Initialisation et injection des vues
        self.init_vues()

        # Connexion des boutons du menu latéral
        self.connecter_menu()

    def init_vues(self):
        """Instancie les sous-vues et les place dans leur onglet respectif."""
        # --- VUE PRODUITS ---
        self.vue_produits = VueProduits(parent=self)
        # Si vous avez une 'page_produits' dans le Designer avec un layout :
        if hasattr(self, "page_produits"):
            layout_produits = self.page_produits.layout()
            if layout_produits is None:
                layout_produits = QVBoxLayout(self.page_produits)
                layout_produits.setContentsMargins(0, 0, 0, 0)
            layout_produits.addWidget(self.vue_produits)

        # --- VUE CATÉGORIES ---
        self.vue_categories = VueCategories(parent=self)
        if hasattr(self, "page_categories"):
            layout_cat = self.page_categories.layout()
            if layout_cat is None:
                layout_cat = QVBoxLayout(self.page_categories)
                layout_cat.setContentsMargins(0, 0, 0, 0)
            layout_cat.addWidget(self.vue_categories)
        else:
            # Solution alternative si la page n'est pas pré-créée dans Qt Designer :
            self.stackedWidget_menu.addWidget(self.vue_categories)

    def connecter_menu(self):
        """Liaison entre les clics sur les boutons du menu et le changement de page."""
        if hasattr(self, "btn_menu_dashboard"):
            self.btn_menu_dashboard.clicked.connect(self.afficher_dashboard)

        if hasattr(self, "btn_menu_produits"):
            self.btn_menu_produits.clicked.connect(self.afficher_produits)

        if hasattr(self, "btn_menu_categories"):
            self.btn_menu_categories.clicked.connect(self.afficher_categories)

    def afficher_dashboard(self):
        if hasattr(self, "page_dashboard"):
            self.stackedWidget_menu.setCurrentWidget(self.page_dashboard)
            if hasattr(self, "titre_action"):
                self.titre_action.setText("📊 TABLEAU DE BORD")

    def afficher_produits(self):
        if hasattr(self, "page_produits"):
            self.stackedWidget_menu.setCurrentWidget(self.page_produits)
        elif hasattr(self, "vue_produits"):
            self.stackedWidget_menu.setCurrentWidget(self.vue_produits)

        if hasattr(self, "titre_action"):
            self.titre_action.setText("📦 GESTION DES PRODUITS")

    def afficher_categories(self):
        """Bascule le QStackedWidget sur la page des catégories."""
        if hasattr(self, "page_categories"):
            self.stackedWidget_menu.setCurrentWidget(self.page_categories)
        elif hasattr(self, "vue_categories"):
            self.stackedWidget_menu.setCurrentWidget(self.vue_categories)

        if hasattr(self, "titre_action"):
            self.titre_action.setText("🏷️ GESTION DES CATÉGORIES")

def lancer_l_interface():
    """Point d'entrée pour démarrer l'interface graphique."""
    app = QApplication(sys.argv)

    # Chargement optionnel du thème QSS s'il existe
    chemin_qss = Path(__file__).resolve().parent / "style_nyc.qss"
    if chemin_qss.exists():
        app.setStyleSheet(chemin_qss.read_text(encoding="utf-8"))

    fenetre = MenuPrincipal()
    fenetre.show()
    sys.exit(app.exec())   

