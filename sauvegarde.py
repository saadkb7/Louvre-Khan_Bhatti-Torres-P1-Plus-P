import os
import time
from utils import chemin, charger_fichier,ecrire_json

def verifier():
    fichier = chemin("sauvegarde.json")
    if not os.path.exists(fichier):
        return False
    with open(fichier, "r", encoding="utf-8") as f:
        contenu = f.read()
    if contenu.strip() == "":
        return False
    donnees = charger_fichier("sauvegarde.json")
    for cle in ["detective", "contexte", "verite"]:
        if cle not in donnees:
            return False
        if donnees[cle] == None:
            return False
    return True

def charger():
    donnees = charger_fichier("sauvegarde.json")
    return donnees["detective"], donnees["contexte"], donnees["verite"]

def sauvegarder(detective, contexte, verite):
    donnees = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": time.strftime("%d/%m/%Y %H:%M:%S")

    }
    ecrire_json(donnees, "sauvegarde.json")

def effacer():
    donnees = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }
    ecrire_json(donnees,"sauvegarde.json")
