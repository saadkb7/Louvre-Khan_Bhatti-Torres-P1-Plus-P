import random
from utils import charger_fichier


def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")
    for enigme in enigmes:
        if enigme["id"] == identifiant:
            return enigme
    return {}


def _normaliser(texte):
    texte = texte.strip().lower()
    texte = texte.replace("é", "e")
    texte = texte.replace("è", "e")
    texte = texte.replace("ê", "e")
    texte = texte.replace("ë", "e")
    texte = texte.replace("à", "a")
    texte = texte.replace("â", "a")
    texte = texte.replace("ä", "a")
    texte = texte.replace("î", "i")
    texte = texte.replace("ï", "i")
    texte = texte.replace("ô", "o")
    texte = texte.replace("ö", "o")
    texte = texte.replace("ù", "u")
    texte = texte.replace("û", "u")
    texte = texte.replace("ü", "u")
    texte = texte.replace("ç", "c")
    return texte

def enigme_logique(detective):
    enigme = _charger_enigme("E01")
    print("\n--- ÉNIGME LOGIQUE ---")
    print(enigme["question"])
    for tentative in range(3):
        reponse = input("Code (3 chiffres) : ").strip()
        if reponse == enigme["reponse"]:
            detective["score"] += 10
            print("Bien vu ! La porte s'ouvre.")
            return True
        print("Code refusé.")
        if tentative < 2:
            print("Indice :", enigme["indice"])
            print("Tentatives restantes :", 2 - tentative)
    detective["score"] -= 10
    print("Vous forcez la porte avec un pied-de-biche. (-10 points)")
    return False


def mots_cles(detective):
    enigme = _charger_enigme("E02")
    print("\n--- RECHERCHE DE MOTS-CLÉS ---")
    print(enigme["texte"])
    print("Quel mot revient le plus souvent dans ce registre ?")
    for tentative in range(3):
        reponse = _normaliser(input("Mot-clé : "))
        if reponse == _normaliser(enigme["reponse"]):
            detective["score"] += 10
            print("Bonne réponse !")
            return True
        detective["score"] -= 2
        print("Mauvaise réponse. (-2 points)")
        if tentative < 2:
            print("Indice :", enigme["indice"])
    print("La bonne réponse était :", enigme["reponse"])
    return False


def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    version = {}
    for proposition in enigme["versions"]:
        if proposition["type"] == verite["type_affaire"]:
            version = proposition

    if version == {}:
        return False
    print("\n--- DÉTECTION D'INCOHÉRENCES ---")
    print(version["question"])
    for lettre in version["choix"]:
        print(lettre + ".", version["choix"][lettre])
    tentatives = 0
    while tentatives < 3:
        reponse = input("Votre choix (A, B ou C) : ").strip().upper()

        if reponse not in version["choix"]:
            print("Choix invalide. Saisissez A, B ou C.")
        elif reponse == version["bonne_reponse"]:
            detective["score"] += 10
            print("Incohérence identifiée !")
            return True
        else:
            tentatives += 1
            detective["score"] -= 3
            print("Mauvaise réponse. (-3 points)")
    bonne_reponse = version["bonne_reponse"]
    print("La bonne réponse était :", bonne_reponse)
    print(version["choix"][bonne_reponse])
    return False


def horaires(detective):
    enigme = _charger_enigme("E04")
    chronologie = enigme["evenements"]
    melange = list(chronologie)
    random.shuffle(melange)
    lettres = "abcdef"
    bonne_reponse = ""
    print("\n--- RECONSTRUCTION D'HORAIRES ---")
    print("Remettez les événements dans l'ordre chronologique.")
    for i in range(len(melange)):
        print(lettres[i] + ")", melange[i]["evenement"])

    for evenement in chronologie:
        for i in range(len(melange)):
            if evenement["lettre"] == melange[i]["lettre"]:
                bonne_reponse += lettres[i]
    reussite = False
    tentatives = 0
    while tentatives < 3 and not reussite:
        reponse = input("Ordre chronologique (ex : a b c d e f) : ")
        reponse = _normaliser(reponse).replace(" ", "")
        tentatives += 1
        if reponse == bonne_reponse:
            detective["score"] += 10
            reussite = True
            print("Chronologie validée !")
        else:
            detective["score"] -= 3
            print("Ordre incorrect. (-3 points)")
            if tentatives < 3:
                print("Indice :", enigme["indice"])
    print("\nChronologie correcte :")
    for evenement in chronologie:
        print(evenement["heure"], "—", evenement["evenement"])
    return reussite


