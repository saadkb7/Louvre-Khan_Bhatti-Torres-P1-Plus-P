import json

def chemin(nom):
    return "data/" + nom

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as fichier:
        return json.load(fichier)

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as fichier:
        fichier.write(message + "\n")

def remplacer_rapport(contenu):
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as fichier:
        fichier.write(contenu)

def trier(scores):
    classement = list(scores.items())
    for i in range(len(classement)):
        for j in range(i + 1, len(classement)):
            if classement[j][1] > classement[i][1]:
                classement[i], classement[j] = classement[j], classement[i]
    return classement
