from utils import charger_fichier

def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)
    personnages = ()
    for personnage in donnees:
        personnages = personnages + (
            (personnage["code"], personnage["nom"], personnage["role"]),
        )
    return personnages
VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")
CODES = {}
for p in VISITEURS + EMPLOYES:
    CODES[p[0]] = p[1]