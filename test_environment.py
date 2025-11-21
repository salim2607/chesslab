import sys
import django
from pathlib import Path

def check_environment():
    print("=== Vérification de l'environnement ChessLab ===")
    
    # Vérifier Python
    print(f"✓ Python version: {sys.version.split()[0]}")
    
    # Vérifier Django
    try:
        import django
        print(f"✓ Django version: {django.__version__}")
    except ImportError:
        print("✗ Django non installé")
        return False
    
    # Vérifier les applications
    try:
        import chess
        print("✓ Bibliothèque chess installée")
    except ImportError:
        print("✗ Bibliothèque chess manquante")
    
    try:
        import rest_framework
        print("✓ Django REST Framework installé")
    except ImportError:
        print("✗ Django REST Framework manquant")
    
    print("=== Vérification terminée ===")
    return True

if __name__ == "__main__":
    check_environment()