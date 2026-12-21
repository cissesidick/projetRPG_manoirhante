def obtenir_fantome(joueur):
    from donnees import FANTOMES
    niveau = joueur["niveau_fantome"]
    return FANTOMES[niveau]


def afficher_fantome(fantome):
    print("Un fantôme apparaît :", fantome["nom"])
    print(fantome["description"])


def se_cacher(joueur, fantome):
    from donnees import PEUR_CACHETTE_RATEE
    from outils import chance
    from joueur import ajouter_peur
    if chance(fantome["cachette"]):
        print("Tu te caches... Le fantôme ne te trouve pas.")
        return True
    else:
        print("Le fantôme t'a trouvé !")
        ajouter_peur(joueur, PEUR_CACHETTE_RATEE)
        return False


def utiliser_bougie(joueur, fantome):
    from outils import chance
    from joueur import possede_objet, retirer_objet
    if possede_objet(joueur, "Bougie"):
        retirer_objet(joueur, "Bougie")
        if chance(fantome["bougie"]):
            print("La lumière chasse le fantôme !")
            return True
        else:
            print("Le fantôme n'a pas peur de ta bougie...")
            return False
    else:
        print("Tu n'as pas de bougie.")
        return False


def fuir(joueur):
    from donnees import PEUR_FUITE, PIECE_SURE
    from joueur import ajouter_peur
    print("Tu cours te réfugier dans le hall !")
    joueur["room"] = PIECE_SURE
    joueur["floor"] = 1
    ajouter_peur(joueur, PEUR_FUITE)


def afficher_boss(joueur):
    from donnees import BOSS
    print(BOSS["nom"], "apparaît !")
    print(BOSS["description"])
    if joueur["boss_rencontre"] == False:
        print(BOSS["phrase_debut"])
        joueur["boss_rencontre"] = True
    else:
        print(BOSS["phrase_retour"])


def bougie_boss(joueur):
    from donnees import BOSS
    from joueur import possede_objet, retirer_objet
    if possede_objet(joueur, "Bougie"):
        retirer_objet(joueur, "Bougie")
        print(BOSS["phrase_bougie"])
        joueur["vie_boss"] = joueur["vie_boss"] - 1
        if joueur["vie_boss"] == 0:
            print(BOSS["phrase_defaite"])
            joueur["boss_vaincu"] = True
        else:
            print(BOSS["phrase_rage"])
    else:
        print("Tu n'as pas de bougie.")


def resister_boss(joueur):
    from donnees import BOSS, PEUR_RESISTANCE_RATEE
    from outils import chance
    from joueur import ajouter_peur
    if joueur["vie_boss"] == BOSS["vie"]:
        pourcentage = BOSS["resister"]
    else:
        pourcentage = BOSS["resister_rage"]
    if chance(pourcentage):
        print(BOSS["phrase_resiste"])
        print("Tu tiens bon face au boss !")
        return True
    else:
        print("Le boss te terrifie...")
        ajouter_peur(joueur, PEUR_RESISTANCE_RATEE)
        return False


def attaque_boss(joueur):
    from donnees import BOSS
    from joueur import ajouter_peur
    if joueur["vie_boss"] == BOSS["vie"]:
        peur = BOSS["attaque"]
    else:
        peur = BOSS["attaque_rage"]
    print(BOSS["nom"], "t'attaque !")
    ajouter_peur(joueur, peur)


def fuir_boss(joueur):
    from donnees import BOSS
    print(BOSS["phrase_fuite"])
    fuir(joueur)


def fight(player, ghost):
    print("Un fantôme apparaît :", ghost["name"], "( niveau", ghost["level"], ")")
    while ghost["hp"] > 0:
        print("Vie du fantôme :", ghost["hp"], "| Ta peur :", player["fear"], "/ 100")
        print("Que fais-tu ? attaquer, bougie, tisane, fuir")
        choix = input("> ")
        while choix != "attaquer" and choix != "bougie" and choix != "tisane" and choix != "fuir":
            print("Choix impossible. Tape : attaquer, bougie, tisane ou fuir")
            choix = input("> ")

        if choix == "fuir":
            print("Tu prends la fuite !")
            return "run"

        if choix == "bougie":
            if "Bougie" in player["bag"]:
                player["bag"].remove("Bougie")
                print("Tu brandis ta bougie ! La lumière brûle le fantôme.")
                ghost["hp"] = ghost["hp"] - 30
            else:
                print("Tu n'as pas de bougie !")

        if choix == "tisane":
            if "Tisane" in player["bag"]:
                player["bag"].remove("Tisane")
                print("Tu bois ta tisane... Tu te sens plus calme.")
                player["fear"] = player["fear"] - 30
                if player["fear"] < 0:
                    player["fear"] = 0
            else:
                print("Tu n'as pas de tisane !")

        if choix == "attaquer":
            degats = player["attack"] - ghost["defense"]
            if degats < 1:
                degats = 1
            print("Tu frappes le fantôme :", degats, "dégâts")
            ghost["hp"] = ghost["hp"] - degats

        if ghost["hp"] > 0:
            peur = ghost["attack"] - player["defense"]
            if peur < 1:
                peur = 1
            print(ghost["name"], "te terrifie : +", peur, "de peur")
            player["fear"] = player["fear"] + peur
            if player["fear"] >= 100:
                player["fear"] = 100
                return "lose"

    print("Le fantôme disparaît !")
    player["xp"] = player["xp"] + ghost["xp"]
    print("Tu gagnes", ghost["xp"], "XP")
    return "win"
    
