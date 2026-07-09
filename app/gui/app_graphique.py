import os
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QDialog
from PyQt6.uic import loadUi

# 1. Définition de la fenêtre d'ajout de produit (Indépendante)
class FenetreEntree(QDialog):
    def __init__(self):
        super().__init__()
        chemin_actuel = os.path.dirname(os.path.abspath(__file__))
        chemin_ui = os.path.join(chemin_actuel, "fenetre_produits.ui")
        if os.path.exists(chemin_ui):
            loadUi(chemin_ui, self)
        else:
            print(f"[Erreur] Le fichier {chemin_ui} est introuvable.")

# 2. Définition du Menu Principal (Indépendant)
class MenuPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        chemin_actuel = os.path.dirname(os.path.abspath(__file__))
        chemin_ui = os.path.join(chemin_actuel, "Wmenu.ui")
        
        if os.path.exists(chemin_ui):
            loadUi(chemin_ui, self)
        else:
            print(f"[Erreur] Le fichier {chemin_ui} est introuvable.")
            
        
        
        if hasattr(self, 'btn_entrees'):
            self.btn_entrees.clicked.connect(self.ouvrir_les_entrees)
        else:
            print("[Alerte] Le bouton 'btn_entrees' n'a pas été trouvé dans menu_principal.ui")

    def ouvrir_les_entrees(self):
        print("[Signal] Ouverture de la fenêtre d'entrée de stock...")
        self.nouvelle_fenetre = FenetreEntree()
        self.nouvelle_fenetre.exec()

def lancer_l_interface():
    app = QApplication(sys.argv)

    # CHARGEMENT GLOBAL : On applique le style à TOUTE l'application
    chemin_actuel = os.path.dirname(os.path.abspath(__file__))
    chemin_qss = os.path.join(chemin_actuel, "style_nyc.qss")
    
    if os.path.exists(chemin_qss):
        with open(chemin_qss, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read()) # <-- On applique sur 'app' au lieu de 'self'
            
    fenetre = MenuPrincipal()
    fenetre.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    lancer_l_interface()
