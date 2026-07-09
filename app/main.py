import sys
import os

# Cette ligne magique indique à Python de regarder aussi dans le dossier parent (GSTOCK)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# IMPORTATION CORRIGÉE : On retire le "app." car on est déjà dans le dossier app
from gui.app_graphique import lancer_l_interface

if __name__ == "__main__":
    print("[GSTOCK] Initialisation et chargement du style New York...")
    
    # Lancement officiel de l'interface graphique style New York
    lancer_l_interface()
