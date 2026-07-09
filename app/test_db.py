import sys
import os

# Cette ligne magique permet à Python de comprendre l'architecture du projet GSTOCK
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import engine

def tester_connexion():
    print("[PostgreSQL] Tentative de connexion à la base de données...")
    try:
        # Tenter d'ouvrir une connexion physique avec le moteur SQLAlchemy
        connexion = engine.connect()
        print("\n✅ SUCCÈS : Python est bien connecté à PostgreSQL via SQLAlchemy !")
        connexion.close()
    except Exception as e:
        print("\n❌ ERREUR : Impossible de se connecter à la base de données.")
        print(f"Détails de l'erreur : {e}")

if __name__ == "__main__":
    tester_connexion()
