

def demander_choix(choix):
    reponse = input("Ton choix : ")
    while reponse not in choix:
        print("Choix impossible. Choisis parmi :", choix)
        reponse = input("Ton choix : ")
    return reponse


def chance(pourcentage):
    import random
    tirage = random.randint(1, 100)
    if tirage <= pourcentage:
        return True
    else:
        return False


def afficher_choix(choix):
    print("Que veux-tu faire ?")
    for un_choix in choix:
        print(un_choix)


def porte_ouverte(joueur, nom_piece):
    from donnees import PIECES
    from joueur import possede_objet
    verrou = PIECES[nom_piece]["verrou"]
    if verrou == None:
        return True
    else:
        if possede_objet(joueur, verrou):
            print("Tu ouvres la porte avec :", verrou)
            return True
        else:
            print("La porte est fermée. Il te faut :", verrou)
            return False


def ramasser_objet(joueur):
    from donnees import PIECES
    from joueur import ajouter_objet
    piece = PIECES[joueur["room"]]
    objet = piece["objet"]
    if objet == None:
        print("Il n'y a rien à ramasser ici.")
    else:
        ajouter_objet(joueur, objet)
        piece["objet"] = None

