import random
from datetime import datetime

def donner_signal():
    """Donne un signal ACHAT ou VENTE"""
    
    signaux = ["ACHETER 📈", "VENDRE 📉"]
    signal = random.choice(signaux)
    confiance = random.randint(70, 99)
    heure = datetime.now().strftime("%H:%M")
    
    print("="*35)
    print("   🤖 AI SIGNALER PRO - AUTO")
    print("="*35)
    print(f" Heure: {heure}")
    print(f" Signal: {signal}")
    print(f" Confiance: {confiance}%")
    print("="*35)

# Lancer
donner_signal()
