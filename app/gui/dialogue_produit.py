import os
from PyQt6.QtWidgets import QDialog, QMessageBox
from PyQt6.QtGui import QDoubleValidator, QIntValidator
from PyQt6.uic import loadUi


class DialogueProduit(QDialog):
    def __init__(self, parent=None, produit_data=None):
        super().__init__(parent)
        
        # Chargement de l'interface .ui
        chemin_actuel = os.path.dirname(os.path.abspath(__file__))
        chemin_ui = os.path.join(chemin_actuel, "dialogue_produit.ui")
        
        if os.path.exists(chemin_ui):
            loadUi(chemin_ui, self)
        else:
            print(f"[Erreur] Le fichier UI est introuvable : {chemin_ui}")

        # Configurer les règles de saisie numérique (Prix & Quantité)
        self.configurer_saisies_numeriques()

        self.produit_data = produit_data
        self.mode_edition = produit_data is not None

        if self.mode_edition:
            self.charger_donnees()

        self.connecter_evenements()

    def configurer_saisies_numeriques(self):
        """Applique les filtres de saisie stricts sur le prix et la quantité"""
        # 1. Filtre pour le PRIX (Décimaux autorisés)
        if hasattr(self, 'lineEdit_prix'):
            validateur_prix = QDoubleValidator(0.0, 999999999.99, 2, self)
            validateur_prix.setNotation(QDoubleValidator.Notation.StandardNotation)
            self.lineEdit_prix.setValidator(validateur_prix)

        # 2. Filtre pour la QUANTITÉ (Entiers stricts uniquement)
        if hasattr(self, 'lineEdit_qte_stock'):
            # Accepte uniquement des nombres entiers de 0 à 999 999 999
            validateur_qte = QIntValidator(0, 999999999, self)
            self.lineEdit_qte_stock.setValidator(validateur_qte)

    def connecter_evenements(self):
        if hasattr(self, 'btn_enregistrer'):
            self.btn_enregistrer.clicked.connect(self.valider)
        if hasattr(self, 'btn_annuler'):
            self.btn_annuler.clicked.connect(self.reject)

    def charger_donnees(self):
        """Pré-remplit la fiche avec les données existantes (Mode Modification)"""
        if hasattr(self, 'lineEdit_code'):
            self.lineEdit_code.setText(self.produit_data.get('code', ''))
            self.lineEdit_code.setEnabled(False)

        if hasattr(self, 'lineEdit_desig'):
            self.lineEdit_desig.setText(self.produit_data.get('nom', ''))

        if hasattr(self, 'combo_categorie'):
            self.combo_categorie.setCurrentText(self.produit_data.get('categorie', ''))

        if hasattr(self, 'lineEdit_prix'):
            self.lineEdit_prix.setText(str(self.produit_data.get('prix', 0.0)))

        # Adaptation pour lineEdit_qte_stock (Conversion en String)
        if hasattr(self, 'lineEdit_qte_stock'):
            self.lineEdit_qte_stock.setText(str(self.produit_data.get('quantite', 0)))

    def valider(self):
        """Contrôle la saisie avant d'accepter"""
        code = self.lineEdit_code.text().strip() if hasattr(self, 'lineEdit_code') else ""
        nom = self.lineEdit_desig.text().strip() if hasattr(self, 'lineEdit_desig') else ""

        if not code or not nom:
            QMessageBox.warning(
                self, 
                "Champs requis", 
                "Le Code et la Désignation du produit sont obligatoires."
            )
            return

        self.accept()

    def get_donnees(self):
        """Retourne le dictionnaire des données avec les conversions de types appropriées"""
        # Récupération du prix (float)
        prix_txt = self.lineEdit_prix.text().strip().replace(',', '.') if hasattr(self, 'lineEdit_prix') else "0"
        try:
            prix_val = float(prix_txt) if prix_txt else 0.0
        except ValueError:
            prix_val = 0.0

        # Récupération de la quantité (int)
        qte_txt = self.lineEdit_qte_stock.text().strip() if hasattr(self, 'lineEdit_qte_stock') else "0"
        try:
            qte_val = int(qte_txt) if qte_txt else 0
        except ValueError:
            qte_val = 0

        return {
            "code": self.lineEdit_code.text().strip() if hasattr(self, 'lineEdit_code') else "",
            "nom": self.lineEdit_desig.text().strip() if hasattr(self, 'lineEdit_desig') else "",
            "categorie": self.combo_categorie.currentText() if hasattr(self, 'combo_categorie') else "",
            "prix": prix_val,
            "quantite": qte_val
        }