import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier

def trouver_personne(code):
    for visiteur in VISITEURS:
        if visiteur[0] == code:
            return "visiteur", visiteur[1], visiteur[2]
    for employe in EMPLOYES:
        if employe[0] == code:
            return "employe", employe[1], employe[2]
    return None, None, None

def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)

    if categorie is None:
        print("Personnage inconnu.")
        return
    temoignages = charger_fichier("temoignages.json")
    fiche = {}
    for personne in temoignages:
        if personne["code"] == code:
            fiche = personne
            break
    if fiche == {}:
        print("Aucun témoignage disponible.")
        return
    implique = code == verite["coupable_principal"] or code == verite["complice"]
    if implique:
        temoignage = random.choice(fiche["coupable"])
    else:
        temoignage = random.choice(fiche["innocent"])
    nerveux = implique
    if random.randint(1, 10) <= 3:
        nerveux = not nerveux
    print("\nVous interrogez", nom, "—", role)
    print(nom, "déclare :", temoignage)
    if nerveux:
        print("Micro-attitude : le témoin paraît nerveux.")
    else:
        print("Micro-attitude : le témoin paraît calme.")
    if code not in contexte["interroges"]:
        contexte["interroges"].append(code)
        detective["score"] += 5
    if categorie == "visiteur" and code not in detective["suspects_identifies"]:
        detective["suspects_identifies"].append(code)
