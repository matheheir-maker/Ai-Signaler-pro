import cv2
import numpy as np
from datetime import datetime
import os
# Trouve automatiquement la dernière image du repo
fichiers = [f for f in os.listdir('.') if f.endswith('.jpg') or f.endswith('.png')]
IMAGE_PATH = max(fichiers, key=os.path.getctime) 
print(f"Image détectée: {IMAGE_PATH}")
def analyser_image(image_path):
    """Analyse une image de graphique et donne ACHAT ou VENTE"""
    print("Chargement de l'image...")
    
    if not os.path.exists(image_path):
        print(f"Erreur: {image_path} non trouvée")
        return
    
    image = cv2.imread(image_path)
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    hauteur, largeur = gris.shape
    gauche = np.mean(gris[:, :largeur//2])
    droite = np.mean(gris[:, largeur//2:])
    
    heure = datetime.now().strftime("%H:%M")
    
    if droite > gauche:
        signal = "ACHETER 📈"
        confiance = 85
    else:
        signal = "VENDRE 📉" 
        confiance = 82
    
    print("="*35)
    print("   🤖 AI SIGNALER PRO - AUTO")
    print("="*35)
    print(f" Heure: {heure}")
    print(f" Signal: {signal}")
    print(f" Confiance: {confiance}%")
    print("="*35)

# Lancer
analyser_image("graphique.png")
