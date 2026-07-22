import cv2
import numpy as np
from datetime import datetime
import os
import time

# Trouve automatiquement la dernière image du repo
fichiers = [f for f in os.listdir('.') if f.endswith('.jpg') or f.endswith('.png')]
IMAGE_PATH = max(fichiers, key=os.path.getctime) 
print(f"Image détectée: {IMAGE_PATH}")

def analyser_image(image_path):
    print("Chargement de l'image...")
    
    if not os.path.exists(image_path):
        print(f"Erreur: {image_path} non trouvée")
        return
    
    image = cv2.imread(image_path)
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    hauteur, largeur = gris.shape
    gauche = np.mean(gris[:, :largeur//2])
    droite = np.mean(gris[:, largeur//2:])
    
    heure = datetime.now().strftime("%H:%M:%S")
    difference = droite - gauche
    
    if difference > 5:
        signal = "🔥 ACHETER 🔥"
        direction = "⬆️ HAUSSE"
    elif difference < -5:
        signal = "💥 VENDRE 💥"
        direction = "⬇️ BAISSE"
    else:
        signal = "⏸️ ATTENDRE"
        direction = "↔️ RANGE"
    
    print(f"\n{'='*40}")
    print(f"    SIGNAL POCKET OPTION - {heure}")
    print(f"{'='*40}")
    print(f"ANALYSE: {direction}")
    print(f"")
    print(f"RECOMMANDATION: {signal}")
    print(f"")
    print(f"ENTREE POUR :")
    print(f"  3s 5s 15s 30s 1min 5min")
    print(f"{'='*40}")
    print(f"Note: Prends le trade juste après le signal")

analyser_image(IMAGE_PATH)
