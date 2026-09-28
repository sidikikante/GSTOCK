from datetime import datetime
from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QDialog, QTableWidgetItem, QWidget
from PyQt6.uic import loadUi

from .dialogue_produit import DialogueProduit


class VueProduits(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        # Chargement dynamique du fichier UI
        chemin_ui = Path(__file__).resolve().parent / "vue_produits.ui"
        if chemin_ui.exists():
            loadUi(str(chemin_ui), self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        self.initialiser_tableau()
        self.setup_filtres()
        self.connecter_boutons()

    def initialiser_tableau(self):
        """Configure les dimensions et l'étirement des colonnes."""
        if not hasattr(self, "table_produits"):
            return

        # Largeurs fixes par colonne (Index colonne, Largeur px)
        self.table_produits.setColumnWidth(0, 80)   # 0: Code
        self.table_produits.setColumnWidth(1, 220)  # 1: Désignation
        self.table_produits.setColumnWidth(2, 130)  # 2: Catégorie
        self.table_produits.setColumnWidth(3, 100)  # 3: Prix
        self.table_produits.setColumnWidth(4, 80)   # 4: Quantité
        self.table_produits.setColumnWidth(5, 100)  # 5: Statut
        self.table_produits.setColumnWidth(6, 90)   # 6: Actions
        self.table_produits.setColumnWidth(7, 160)  # 7: Saisi par
        self.table_produits.setColumnWidth(8, 120)  # 8: Saisi le

        # Étirer la dernière colonne pour occuper le reste de l'écran
        header = self.table_produits.horizontalHeader()
        header.setStretchLastSection(True)

    def setup_filtres(self):
        """Configure le filtrage en direct."""
        if hasattr(self, "lineEdit_txt_recherche_produit"):
            self.lineEdit_txt_recherche_produit.textChanged.connect(self.filtrer_tableau)
        if hasattr(self, "combo_filtre_categorie"):
            self.combo_filtre_categorie.currentTextChanged.connect(self.filtrer_tableau)

    def filtrer_tableau(self):
        """Filtre les lignes selon le texte recherché et la catégorie."""
        if not hasattr(self, "table_produits"):
            return

        texte = (
            self.lineEdit_txt_recherche_produit.text().lower().strip()
            if hasattr(self, "lineEdit_txt_recherche_produit")
            else ""
        )
        categorie = (
            self.combo_filtre_categorie.currentText()
            if hasattr(self, "combo_filtre_categorie")
            else "Toutes les catégories"
        )

        for row in range(self.table_produits.rowCount()):
            item_code = self.table_produits.item(row, 0).text().lower() if self.table_produits.item(row, 0) else ""
            item_nom = self.table_produits.item(row, 1).text().lower() if self.table_produits.item(row, 1) else ""
            item_cat = self.table_produits.item(row, 2).text() if self.table_produits.item(row, 2) else ""

            match_txt = (texte in item_code) or (texte in item_nom)
            match_cat = (categorie in ("Toutes les catégories", "")) or (item_cat == categorie)

            self.table_produits.setRowHidden(row, not (match_txt and match_cat))

    def connecter_boutons(self):
        """Connecte les signaux de l'interface."""
        if hasattr(self, "btn_ajouter_produit"):
            self.btn_ajouter_produit.clicked.connect(self.ouvrir_fiche_ajout)

    def ouvrir_fiche_ajout(self):
        """Instancie le formulaire modal et ajoute le produit validé."""
        dialogue = DialogueProduit(parent=self)
        if dialogue.exec() == QDialog.DialogCode.Accepted:
            donnees = dialogue.get_donnees()
            self.ajouter_produit_dans_tableau(donnees)

    def ajouter_produit_dans_tableau(self, donnees: dict):
        """Insère et formate les 9 colonnes dans le QTableWidget."""
        if not hasattr(self, "table_produits"):
            return

        row = self.table_produits.rowCount()
        self.table_produits.insertRow(row)

        quantite = int(donnees.get("quantite", 0))
        prix = float(donnees.get("prix", 0.0))

        # Détermination du statut selon le niveau de stock
        if quantite <= 0:
            statut = "Rupture"
        elif quantite <= 5:
            statut = "Stock Faible"
        else:
            statut = "En Stock"

        date_du_jour = datetime.now().strftime("%d/%m/%Y %H:%M")

        # 0: Code
        item_code = QTableWidgetItem(str(donnees.get("code", "")))
        item_code.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table_produits.setItem(row, 0, item_code)

        # 1: Désignation
        item_nom = QTableWidgetItem(str(donnees.get("nom", "")))
        self.table_produits.setItem(row, 1, item_nom)

        # 2: Catégorie
        item_cat = QTableWidgetItem(str(donnees.get("categorie", "")))
        self.table_produits.setItem(row, 2, item_cat)

        # 3: Prix (Aligné à droite)
        item_prix = QTableWidgetItem(f"{prix:,.2f}")
        item_prix.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.table_produits.setItem(row, 3, item_prix)

        # 4: Quantité (Aligné au centre/droite)
        item_qte = QTableWidgetItem(str(quantite))
        item_qte.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table_produits.setItem(row, 4, item_qte)

        # 5: Statut (Centré)
        item_statut = QTableWidgetItem(statut)
        item_statut.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table_produits.setItem(row, 5, item_statut)

        # 6: Actions
        item_actions = QTableWidgetItem("Détails")
        item_actions.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table_produits.setItem(row, 6, item_actions)

        # 7: Saisi par
        item_user = QTableWidgetItem(str(donnees.get("utilisateur", "Admin")))
        self.table_produits.setItem(row, 7, item_user)

        # 8: Saisi le
        item_date = QTableWidgetItem(donnees.get("date_creation", date_du_jour))
        item_date.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
        self.table_produits.setItem(row, 8, item_date)