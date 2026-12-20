from utils import trier
from utils import charger_fichier
from personnages import CODES, VISITEURS

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        indices = ["I01", "I07", "I09", "I10"]
    else:
        indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")
    return indices


def _cibles(role, verite):
    implique = []
    innocente = []

    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            implique.append(complice)
        elif coupable != None:
            implique.append(coupable)
    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable != None:
            implique.append(coupable)
    elif role == "extrait_camera":
        if piege != None:
            implique.append(piege)
        elif coupable != None:
            implique.append(coupable)
    elif role == "mise_en_scene":
        if piege != None:
            implique.append(piege)
    elif role == "alibi_solide":
        for visiteur in VISITEURS:
            if visiteur[0] != coupable and visiteur[0] != piege:
                innocente.append(visiteur[0])
    elif role == "faux_vol":
        for visiteur in VISITEURS:
            innocente.append(visiteur[0])
    return implique, innocente


def cartes_trouvees(detective, verite):
    indices = charger_fichier("indices.json")
    cartes = []
    for indice in indices:
        if indice["id"] in detective["indices_trouves"]:
            implique, innocente = _cibles(indice["role"], verite)
            indice["implique"] = implique
            indice["innocente"] = innocente
            cartes.append(indice)
    return cartes


def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]
    cartes = cartes_trouvees(detective, verite)
    for carte in cartes:
        for code in carte["implique"]:
            scores[code] += 15
        for code in carte["innocente"]:
            scores[code] -= 20
    hypotheses = []

    for code in scores:
        if scores[code] > 100:
            scores[code] = 100
        elif scores[code] < 0:
            scores[code] = 0
        if scores[code] >= 70:
            hypotheses.append(CODES[code] + " : très suspect, concentrez vos recherches.")
        elif scores[code] >= 45:
            hypotheses.append(CODES[code] + " : suspect, à interroger en priorité.")
        elif scores[code] <= 10:
            hypotheses.append(CODES[code] + " : quasiment innocenté.")
    detective["hypotheses"] = hypotheses
    return scores


def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)
    if len(cartes) == 0:
        print("Aucun indice trouvé")
    for carte in cartes:
        print(carte["id"], "-", carte["titre"])
        print(carte["texte"])
        for code in carte["implique"]:
            print("Impliqué :", CODES[code])
        for code in carte["innocente"]:
            print("Innocenté :", CODES[code])

def afficher_scores(scores):
    classement = trier(scores)
    print("Classement des suspects :")
    for personnage in classement:
        code = personnage[0]
        score = personnage[1]

        print(CODES[code], ":", score, "/100")