import os
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QDialog ,QWidget,QTableWidgetItem
from PyQt6.uic import loadUi
# 1. AJOUT : Importation de la fiche produit modale
# Assurez-vous que dialogue_produit.py est dans le même dossier
from .dialogue_produit import DialogueProduit
# 1. Définition de la fenêtre d'ajout de produit (Indépendante)
class FenetreProduit(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Chargement de l'interface graphique .ui
        chemin_actuel = os.path.dirname(os.path.abspath(__file__))
        chemin_ui = os.path.join(chemin_actuel, "Gestion_Produits.ui")
        
        if os.path.exists(chemin_ui):
            loadUi(chemin_ui, self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        # 2. AJOUT : Uniformisation de la police à 13pt pour toute la vue
        #`police = self.font()
       # police.setPointSize(13)
        #self.setFont(police)

        # Initialisation de la logique de filtrage (existant)
        self.setup_filtres()
        
        # 3. AJOUT : Connexion des boutons d'action
        self.connecter_boutons()

    def setup_filtres(self):
        """Configure le filtrage en temps réel sur changement de texte ou de combo"""
        if hasattr(self, 'lineEdit_txt_recherche_produit') and hasattr(self, 'combo_filtre_categorie'):
            self.lineEdit_txt_recherche_produit.textChanged.connect(self.filtrer_tableau)
            self.combo_filtre_categorie.currentTextChanged.connect(self.filtrer_tableau)

    def filtrer_tableau(self):
        """Algorithme de filtrage sur le code, le nom et la catégorie"""
        if not hasattr(self, 'table_produits'):
            return

        texte = self.lineEdit_txt_recherche_produit.text().lower().strip()
        categorie = self.combo_filtre_categorie.currentText()

        for row in range(self.table_produits.rowCount()):
            item_code = self.table_produits.item(row, 0).text().lower() if self.table_produits.item(row, 0) else ""
            item_nom = self.table_produits.item(row, 1).text().lower() if self.table_produits.item(row, 1) else ""
            item_cat = self.table_produits.item(row, 2).text() if self.table_produits.item(row, 2) else ""

            match_txt = (texte in item_code) or (texte in item_nom)
            match_cat = (categorie == "Toutes les catégories") or (item_cat == categorie)

            # Masquer la ligne si elle ne correspond pas aux deux critères
            self.table_produits.setRowHidden(row, not (match_txt and match_cat))

    # -------------------------------------------------------------------
    # 4. AJOUT : NOUVELLE SECTION - LOGIQUE D'ACTION (CRUD)
    # -------------------------------------------------------------------

    def connecter_boutons(self):
        """Liaison entre le bouton Nouveau et la méthode d'ouverture de la fiche"""
        if hasattr(self, 'btn_ajouter_produit'):
            # Signal 'clicked' -> Slot 'ouvrir_fiche_ajout'
            self.btn_ajouter_produit.clicked.connect(self.ouvrir_fiche_ajout)

    def ouvrir_fiche_ajout(self):
        """Instancie et ouvre la Fiche Produit en mode Modale (bloque le fond)"""
        # Création de l'instance du dialogue modale
        dialogue = DialogueProduit(parent=self)
        
        # dialogue.exec() affiche la fenêtre et attend la réponse de l'utilisateur
        # DialogCode.Accepted signifie que l'utilisateur a cliqué sur 'Enregistrer'
        if dialogue.exec() == QDialog.DialogCode.Accepted:
            # Récupération du dictionnaire de données saisies dans la fiche
            donnees = dialogue.get_donnees()
            
            # Ajout immédiat des données dans le QTableWidget
            self.ajouter_produit_dans_tableau(donnees)

    def ajouter_produit_dans_tableau(self, donnees):
        """Insère les données de la fiche à la fin du QTableWidget (table_produits)"""
        if not hasattr(self, 'table_produits'):
            return

        # Récupère l'index de la dernière ligne et insère une nouvelle ligne vide
        row = self.table_produits.rowCount()
        self.table_produits.insertRow(row)

        # Remplissage des cellules avec les QTableWidgetItem
        # Colonne 0 : Code
        self.table_produits.setItem(row, 0, QTableWidgetItem(donnees.get("code", "")))
        # Colonne 1 : Nom / Désignation
        self.table_produits.setItem(row, 1, QTableWidgetItem(donnees.get("nom", "")))
        # Colonne 2 : Catégorie
        self.table_produits.setItem(row, 2, QTableWidgetItem(donnees.get("categorie", "")))
        # Colonne 3 : Prix
        self.table_produits.setItem(row, 3, QTableWidgetItem(str(donnees.get("prix", 0.0))))
        # Colonne 4 : Quantité
        self.table_produits.setItem(row, 4, QTableWidgetItem(str(donnees.get("quantite", 0))))




# 2. Définition du Menu Principal (Indépendant)
class MenuPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        chemin_actuel = os.path.dirname(os.path.abspath(__file__))
        chemin_ui = os.path.join(chemin_actuel, "Wmenu.ui")
        
        if os.path.exists(chemin_ui):
            loadUi(chemin_ui, self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        # Intégration de la Vue Produit dans le QStackedWidget
        self.init_vues()
        # Connexion des boutons du menu latéral
        self.connecter_menu()

    def init_vues(self):
        if hasattr(self, 'stackedWidget_menu'):
            # Instanciation et ajout de la vue produits au StackedWidget
            self.vue_produits = FenetreProduit(parent=self)
            self.index_page_produits = self.stackedWidget_menu.addWidget(self.vue_produits)

    def connecter_menu(self):
        # Bouton Dashboard (Page 0 du StackedWidget)
        if hasattr(self, 'btn_menu_dashboard'):
            self.btn_menu_dashboard.clicked.connect(self.afficher_dashboard)
            
        # Bouton Produits (Bascule sur la vue produits ajoutée)
        if hasattr(self, 'btn_menu_produits'):
            self.btn_menu_produits.clicked.connect(self.afficher_produits)

    def afficher_dashboard(self):
        if hasattr(self, 'stackedWidget_menu') and hasattr(self, 'page_dashboard'):
            self.stackedWidget_menu.setCurrentWidget(self.page_dashboard)
            if hasattr(self, 'titre_action'):
                self.titre_action.setText("📊 TABLEAU DE BORD")

    def afficher_produits(self):
        if hasattr(self, 'stackedWidget_menu'):
            self.stackedWidget_menu.setCurrentWidget(self.vue_produits)
            if hasattr(self, 'titre_action'):
                self.titre_action.setText("📦 GESTION DES PRODUITS")


def lancer_l_interface():
    app = QApplication(sys.argv)

    # Application du thème QSS global
    chemin_actuel = os.path.dirname(os.path.abspath(__file__))
    chemin_qss = os.path.join(chemin_actuel, "style_nyc.qss")
    
    if os.path.exists(chemin_qss):
        with open(chemin_qss, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
            
    fenetre = MenuPrincipal()
    fenetre.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    lancer_l_interface()
