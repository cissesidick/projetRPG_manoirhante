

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

