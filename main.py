import time
from jeu import debuter_enquete
def titre():
    print("                    LE MYSTÈRE DU LOUVRE")
    time.sleep(0.5)
    print("                 Bienvenue au musée du Louvre")
    time.sleep(0.5)
    print("        Quatre bijoux ont mystérieusement disparu...")
    time.sleep(0.5)
    print("        A vous de résoudre cette affaire, Détective !")

def main():
    nom_saisi = input("Nom du détective : ").strip()
    while nom_saisi == "":
        nom_saisi = input("Nom du détective : ").strip()
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    titre()
    print("Détective " + nom_saisi + ", l'enquête commence !")
    time.sleep(1)
    debuter_enquete(detective)
if __name__ == "__main__":
    main()

