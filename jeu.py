import random
from utils import charger_fichier, ecrire_json, noter_au_journal
from personnages import VISITEURS, EMPLOYES, CODES
from sauvegarde import verifier, charger, sauvegarder


def entrer():
    input("\nAppuyez sur Entrée pour continuer...")


def _generer_partie():
    types = ("voleur_unique", "voleur_complice", "faux_vol", "mise_en_scene")
    type_affaire = random.choice(types)
    coupable = None
    complice = None
    innocente = None

    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)[0]
    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    if type_affaire == "mise_en_scene":
        innocents = []
        for visiteur in VISITEURS:
            if visiteur[0] != coupable:
                innocents.append(visiteur[0])
        innocente = random.choice(innocents)
    scores = {}
    for personnage in VISITEURS + EMPLOYES:
        scores[personnage[0]] = random.randint(5, 30)
    total = 0
    for objet in charger_fichier("objets_voles.json"):
        total += objet["valeur_estimee"]
    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": total,
        "scores_de_base": scores
    }
    ecrire_json(verite, "verite_partie.json")
    return verite


def _afficher_etat(detective, verite):
    print("\n--- État de l'enquête — Chapitre", detective["chapitre"], "---")
    print("Score du détective :", detective["score"])
    noms = []
    for code in detective["suspects_identifies"]:
        noms.append(CODES[code])
    indices = detective["indices_trouves"]
    if verite["type_affaire"] == "faux_vol":
        total_indices = 4
    elif verite["type_affaire"] == "mise_en_scene":
        total_indices = 8
    else:
        total_indices = 7
    print("Suspects identifiés (" + str(len(noms)) + "/" +
          str(len(VISITEURS)) + ") :", ", ".join(noms))
    print("Indices trouvés (" + str(len(indices)) + "/" +
          str(total_indices) + ") :", ", ".join(indices))


def _chapitre1(detective, contexte, verite):
    print("\nCHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("Le directeur du Louvre vous contacte en urgence.")
    print("Détective", detective["nom"], ", quatre bijoux ont disparu !")
    objets = charger_fichier("objets_voles.json")
    print("\nListe des pièces disparues :")
    for objet in objets:
        print(objet["id"], "—", objet["nom"], "—",
              objet["vitrine"], ",", objet["emplacement"], "—",
              objet["valeur_estimee"], "€")
    print("Valeur totale estimée :", verite["vol_au_depart"], "€")
    noter_au_journal("Chapitre 1 : découverte du vol au Louvre.")
    detective["chapitre"] = 2


def debuter_enquete(detective):
    reprise = False
    if verifier():
        choix = input("Reprendre la partie sauvegardée ? (oui/non) : ").strip().lower()

        while choix != "oui" and choix != "non":
            choix = input("Répondez oui ou non : ").strip().lower()
        if choix == "oui":
            detective, contexte, verite = charger()
            reprise = True
            _afficher_etat(detective, verite)
    if not reprise:
        verite = _generer_partie()
        contexte = {"interroges": []}
    if detective["chapitre"] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
        entrer()
    print("Fin de l'étape 1. Votre progression est sauvegardée.")