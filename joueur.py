
def creer_joueur(nom):
    from donnees import BOSS, PIECE_DEPART
    return {
        "name": nom,
        "floor": 1,
        "peur": 0,
        "inventaire": [],
        "room": PIECE_DEPART,
        "visitees": [PIECE_DEPART],
        "niveau_fantome": 1,
        "fantome_banni": False,
        "vie_boss": BOSS["vie"],
        "boss_vaincu": False,
        "boss_rencontre": False,
    }
    
    
def afficher_peur(joueur):
    peur = joueur["peur"]
    print("Ton niveau de peur est de", peur, "%")


def ajouter_peur(joueur, quantite):
    from donnees import PEUR_MAX
    peur = joueur["peur"] + quantite
    if peur > PEUR_MAX:
        peur = PEUR_MAX
    joueur["peur"] = peur
    print("Ta peur a augmenté de", quantite, "%")
    afficher_peur(joueur)


def diminuer_peur(joueur, quantite):
    peur = joueur["peur"] - quantite
    if peur < 0:
        peur = 0
    joueur["peur"] = peur
    print("Ta peur a diminué de", quantite, "%")
    afficher_peur(joueur)


def est_evanoui(joueur):
    from donnees import PEUR_MAX
    if joueur["peur"] >= PEUR_MAX:
        return True
    else:
        return False


def a_gagne(joueur):
    from donnees import PIECE_SORTIE
    if joueur["room"] == PIECE_SORTIE and joueur["boss_vaincu"] == True:
        return True
    else:
        return False


def afficher_rang(joueur):
    from donnees import RANGS
    for rang in RANGS:
        if joueur["peur"] <= rang["peur_max"]:
            print("Ton rang :", rang["nom"])
            print(rang["message"])
            return


def ajouter_objet(joueur, objet):
    joueur["inventaire"].append(objet)
    print("Tu as ramassé :", objet)


def afficher_inventaire(joueur):
    inventaire = joueur["inventaire"]
    if inventaire == []:
        print("Ton inventaire est vide.")
    else:
        print("Ton inventaire :")
        for objet in inventaire:
            print(objet)


def possede_objet(joueur, objet):
    if objet in joueur["inventaire"]:
        return True
    else:
        return False


def retirer_objet(joueur, objet):
    joueur["inventaire"].remove(objet)
    print("Tu as utilisé :", objet)
    

