from pathlib import Path
from PyQt6.QtWidgets import QDialog, QTableWidgetItem, QWidget
from PyQt6.uic import loadUi

from .dialogue_produit import DialogueProduit


class VueProduits(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Chargement de l'interface graphique .ui
        chemin_ui = Path(__file__).resolve().parent / "vue_produits.ui"
        if chemin_ui.exists():
            loadUi(str(chemin_ui), self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        self.setup_filtres()
        self.connecter_boutons()

    def setup_filtres(self):
        """Configure le filtrage en temps réel sur saisie ou changement de catégorie."""
        if hasattr(self, "lineEdit_txt_recherche_produit"):
            self.lineEdit_txt_recherche_produit.textChanged.connect(self.filtrer_tableau)
        if hasattr(self, "combo_filtre_categorie"):
            self.combo_filtre_categorie.currentTextChanged.connect(self.filtrer_tableau)

    def filtrer_tableau(self):
        """Filtre les lignes du tableau selon le texte et la catégorie sélectionnée."""
        if not hasattr(self, "table_produits"):
            return

        texte = self.lineEdit_txt_recherche_produit.text().lower().strip()
        categorie = self.combo_filtre_categorie.currentText()

        for row in range(self.table_produits.rowCount()):
            item_code = self.table_produits.item(row, 0).text().lower() if self.table_produits.item(row, 0) else ""
            item_nom = self.table_produits.item(row, 1).text().lower() if self.table_produits.item(row, 1) else ""
            item_cat = self.table_produits.item(row, 2).text() if self.table_produits.item(row, 2) else ""

            match_txt = (texte in item_code) or (texte in item_nom)
            match_cat = (categorie == "Toutes les catégories") or (item_cat == categorie)

            self.table_produits.setRowHidden(row, not (match_txt and match_cat))

    def connecter_boutons(self):
        if hasattr(self, "btn_ajouter_produit"):
            self.btn_ajouter_produit.clicked.connect(self.ouvrir_fiche_ajout)

    def ouvrir_fiche_ajout(self):
        dialogue = DialogueProduit(parent=self)
        if dialogue.exec() == QDialog.DialogCode.Accepted:
            donnees = dialogue.get_donnees()
            self.ajouter_produit_dans_tableau(donnees)

    def ajouter_produit_dans_tableau(self, donnees: dict):
        if not hasattr(self, "table_produits"):
            return

        row = self.table_produits.rowCount()
        self.table_produits.insertRow(row)

        self.table_produits.setItem(row, 0, QTableWidgetItem(donnees.get("code", "")))
        self.table_produits.setItem(row, 1, QTableWidgetItem(donnees.get("nom", "")))
        self.table_produits.setItem(row, 2, QTableWidgetItem(donnees.get("categorie", "")))
        self.table_produits.setItem(row, 3, QTableWidgetItem(str(donnees.get("prix", 0.0))))
        self.table_produits.setItem(row, 4, QTableWidgetItem(str(donnees.get("quantite", 0))))