def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        indices == ["I01", "I07", "I09", "I10"]
    else:
        indices == ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]

    if type_affaire =="mise_en_scene":
        indices.append("I08")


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
    elif role == "extrait-camera":

    return implique, innocente

