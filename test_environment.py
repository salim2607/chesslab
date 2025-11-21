import sys
import django
from pathlib import Path

def check_environment():
    print("=== Vérification de l'environnement ChessLab ===")
    
    # Python
    print(f"✓ Python version: {sys.version}")
    
    # Django
    print(f"✓ Django version: {django.__version__}")
    
    # Chess
    try:
        import chess
        print("✓ Bibliothèque chess installée")
    except ImportError:
        print("✗ Bibliothèque chess manquante")
    
    # Stockfish
    try:
        import platform
        if platform.system() == "Windows":
            stockfish_path = 'C:\\Program Files\\Stockfish\\stockfish.exe'
        else:
            stockfish_path = '/usr/local/bin/stockfish'
        
        from stockfish import Stockfish
        stockfish = Stockfish(stockfish_path)
        print("✓ Stockfish détecté et fonctionnel")
    except Exception as e:
        print(f"✗ Problème avec Stockfish: {e}")
    
    print("=== Vérification terminée ===")

if __name__ == "__main__":
    check_environment()