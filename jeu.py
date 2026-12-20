import random
from utils import charger_fichier, ecrire_json, noter_au_journal
from personnages import VISITEURS, EMPLOYES, CODES
from sauvegarde import verifier, charger, sauvegarder
from indices import choisir_indices, analyser, afficher_cartes, afficher_scores
from mini_jeux import enigme_logique, mots_cles, incoherence, horaires
from enquete import interroger
from sauvegarde import effacer
from utils import remplacer_rapport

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



def _relever_indice(detective, code, verite):
    indices = choisir_indices(verite["type_affaire"])

    if code in indices and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print("[+ Indice", code, "ajouté à votre dossier]")


def _chapitre2(detective, contexte, verite):
    print("\nCHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("Vous examinez les vitrines V12, V14, V16 et V18.")
    print("Le système d'alarme a été neutralisé.")

    _relever_indice(detective, "I01", verite)

    print("Vous devez accéder à la salle des caméras.")

    if enigme_logique(detective):
        print("La porte s'ouvre grâce au code.")
    else:
        print("Vous accédez à la salle après avoir forcé la porte.")

    print("Les images sont récupérées pour être analysées.")

    noter_au_journal("Chapitre 2 : inspection de la scène.")

    detective["chapitre"] = 3


def _chapitre3(detective, contexte, verite):
    print("\nCHAPITRE 3 — INTERROGATOIRES")

    print("\nListe des visiteurs :")

    for visiteur in VISITEURS:
        print(visiteur[0], "-", visiteur[1], "-", visiteur[2])

    print("\nListe des employés :")

    for employe in EMPLOYES:
        print(employe[0], "-", employe[1], "-", employe[2])

    print("Saisissez un code, aide ou suite.")

    code = ""

    while code != "SUITE":
        code = input("Code : ").strip().upper()

        if code == "AIDE":
            for personnage in VISITEURS + EMPLOYES:
                print(personnage[0], "-", personnage[1])

        elif code in CODES:
            interroger(detective, code, verite, contexte)

        elif code != "SUITE":
            print("Code inconnu.")

    print("Un gardien vous remet le registre de nuit.")

    _relever_indice(detective, "I03", verite)

    if mots_cles(detective):
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")

    _relever_indice(detective, "I05", verite)

    noter_au_journal("Chapitre 3 : interrogatoires terminés.")

    detective["chapitre"] = 4


def _chapitre4(detective, contexte, verite):
    print("\nCHAPITRE 4 — ANALYSE DES INDICES")
    print("Le laboratoire et le service vidéo rendent leurs conclusions.")

    _relever_indice(detective, "I02", verite)
    _relever_indice(detective, "I06", verite)
    _relever_indice(detective, "I08", verite)

    afficher_cartes(detective, verite)

    incoherence(detective, verite)

    scores = analyser(detective, verite)
    afficher_scores(scores)

    noter_au_journal("Chapitre 4 : analyse des indices terminée.")

    detective["chapitre"] = 5


def _chapitre5(detective, contexte, verite):
    print("\nCHAPITRE 5 — RECONSTITUTION CHRONOLOGIQUE")
    print("Vous devez reconstituer les événements de la nuit.")

    if horaires(detective):
        _relever_indice(detective, "I07", verite)
        _relever_indice(detective, "I09", verite)

    afficher_cartes(detective, verite)

    noter_au_journal("Chapitre 5 : reconstitution des horaires.")

    detective["chapitre"] = 6


def _chapitre6(detective, contexte, verite):
    print("\nCHAPITRE 6 — ACCUSATION FINALE")

    _relever_indice(detective, "I10", verite)

    scores = analyser(detective, verite)
    afficher_scores(scores)

    codes_visiteurs = []
    codes_employes = []

    for visiteur in VISITEURS:
        codes_visiteurs.append(visiteur[0])

    for employe in EMPLOYES:
        codes_employes.append(employe[0])

    accuse = input("Coupable (V01 à V07 ou aucun) : ").strip().upper()

    while accuse not in codes_visiteurs and accuse != "AUCUN":
        print("Code invalide.")
        accuse = input("Coupable : ").strip().upper()

    complice = None

    if accuse == "AUCUN":
        accuse = None

    else:
        complice = input("Complice (E01 à E05 ou aucun) : ").strip().upper()

        while complice not in codes_employes and complice != "AUCUN":
            print("Code invalide.")
            complice = input("Complice : ").strip().upper()

        if complice == "AUCUN":
            complice = None

    _conclure(detective, contexte, verite, accuse, complice)


def _conclure(detective, contexte, verite, code_accuse, code_complice):
    coupable = verite["coupable_principal"]
    complice = verite["complice"]

    print("\n" + "=" * 60)
    print("                         VERDICT")
    print("=" * 60)

    if code_accuse == coupable and code_complice == complice:
        denouement = "affaire_resolue"
        detective["score"] += 60
        print("Félicitations ! Vous avez résolu l'affaire.")

        if verite["type_affaire"] == "faux_vol":
            print("Les bijoux n'ont jamais quitté le musée.")

    elif code_accuse == None:
        denouement = "affaire_non_resolue"
        detective["score"] += 5
        print("L'affaire reste non résolue.")

    elif code_accuse == coupable and complice != None:
        denouement = "coupable_trouve_complice_manquant"
        detective["score"] += 30
        print("Le coupable est identifié, mais son complice échappe à la justice.")

    else:
        denouement = "erreur_judiciaire"
        detective["score"] += 10
        print("Vous avez accusé une personne innocente.")

    nom_coupable = "Aucun"
    nom_complice = "Aucun"
    nom_accuse = "Aucun"
    nom_complice_accuse = "Aucun"

    if coupable != None:
        nom_coupable = CODES[coupable]

    if complice != None:
        nom_complice = CODES[complice]

    if code_accuse != None:
        nom_accuse = CODES[code_accuse]

    if code_complice != None:
        nom_complice_accuse = CODES[code_complice]

    print("Type d'affaire réel :", verite["type_affaire"])
    print("Coupable réel :", nom_coupable)
    print("Complice réel :", nom_complice)
    print("Score final :", detective["score"])

    rapport = "RAPPORT FINAL DE L'ENQUÊTE\n"
    rapport += "Détective : " + detective["nom"] + "\n"
    rapport += "Type d'affaire : " + verite["type_affaire"] + "\n"
    rapport += "Coupable réel : " + nom_coupable + "\n"
    rapport += "Complice réel : " + nom_complice + "\n"
    rapport += "Coupable accusé : " + nom_accuse + "\n"
    rapport += "Complice accusé : " + nom_complice_accuse + "\n"
    rapport += "Dénouement : " + denouement + "\n"
    rapport += "Score final : " + str(detective["score"])

    remplacer_rapport(rapport)

    noter_au_journal(denouement + " - Score : " + str(detective["score"]))

    print("Rapport final enregistré dans data/rapport_final.txt")
    print("Journal enregistré dans data/journal_enquete.txt")
    print("Merci d'avoir enquêté, Détective", detective["nom"])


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

    if detective["chapitre"] == 2:
        _chapitre2(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
        entrer()

    if detective["chapitre"] == 3:
        _chapitre3(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
        entrer()

    if detective["chapitre"] == 4:
        _chapitre4(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
        entrer()

    if detective["chapitre"] == 5:
        _chapitre5(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)
        entrer()

    if detective["chapitre"] == 6:
        _chapitre6(detective, contexte, verite)
        effacer()
