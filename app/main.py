# On importe la fonction de lancement depuis le dossier gui
from app.gui.app_graphique import lancer_l_interface

if __name__ == "__main__":
    print("[GSTOCK] Démarrage de l'application...")
    
    # 1. Vous pourrez lancer vos vérifications de base de données ici
    # models.Base.metadata.create_all(bind=engine)
    
    # 2. Lancement officiel de l'interface graphique style New York
    lancer_l_interface()