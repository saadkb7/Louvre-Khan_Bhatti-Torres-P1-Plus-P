import time
def titre ():
    print("                    LE MYSTÈRE DU LOUVRE")
    time.sleep(0.5)
    print("                Bienvenue au musée du Louvre")
    time.sleep(0.5)
    print("        Quatre bijoux ont mystérieusement disparu...")
    time.sleep(0.5)
    print("        A vous de résoudre cette affaire, Détective !")


def main():
    titre()
    nom_saisi = input("Nom du joueur:  ")
    while nom_saisi == "":
        nom_saisi = input("Nom du joueur:  ")


    detective = {
         "nom": nom_saisi,
         "chapitre": 1,
         "score": 0,
         "suspects_identifies": [],
         "indices_trouves": []
    }
if __name__=="__main__":
    main()


