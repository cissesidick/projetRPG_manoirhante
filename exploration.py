FLOORS = ["Sous-sol", "Rez-de-chaussée", "Premier étage"]

MAP = [
    ["chaufferie", "cave"],
    ["hall", "salon", "cuisine", "garage"],
    ["couloir", "chambre"]
]

ROOM_TEXT = {
    "chaufferie": "Une vieille chaudière gronde dans le noir.",
    "cave": "Il fait noir et humide. Quelque chose respire dans le coin.",
    "hall": "Un grand hall poussiéreux. La porte d'entrée s'est refermée derrière toi.",
    "salon": "Des fauteuils couverts de draps blancs. Une horloge s'est arrêtée à minuit.",
    "cuisine": "Une odeur de soupe froide. Les casseroles bougent encore.",
    "garage": "Une vieille voiture couverte de toiles d'araignée.",
    "couloir": "Un long couloir. Les portraits te suivent du regard.",
    "chambre": "Un lit à baldaquin. Le rideau bouge tout seul."
}


def show_room(player):
    print("")
    print("Étage :", FLOORS[player["floor"]]) 
    print("Tu es dans :", player["room"])
    print(ROOM_TEXT[player["room"]])
    print("Pièces de cet étage :", MAP[player["floor"]])


def show_map(player):
    print(" CARTE ")
    print("Premier étage   :", MAP[2])
    print("Rez-de-chaussée :", MAP[1])
    print("Sous-sol        :", MAP[0])
    print("Tu es dans :", player["room"])


def show_help():
    print("Commandes : nom d'une pièce, monter, descendre, carte, aide, quitter")


def start_game(name):
    player = {"name": name, "room": "hall", "floor": 1}
    print("Bienvenue", name, "!")
    show_help()
    show_room(player)

    running = True
    while running:
        command = input("> ")

        if command == player["room"]:
            print("Tu es déjà dans cette pièce.")
        elif command in MAP[player["floor"]]:
            player["room"] = command
            show_room(player)
        elif command == "monter" and player["floor"] < 2:
            player["floor"] = player["floor"] + 1
            player["room"] = MAP[player["floor"]][0]
            show_room(player)
        elif command == "monter":
            print("Tu es déjà au dernier étage.")
        elif command == "descendre" and player["floor"] > 0:
            player["floor"] = player["floor"] - 1
            player["room"] = MAP[player["floor"]][0]
            show_room(player)
        elif command == "descendre":
            print("Tu es déjà tout en bas.")
        elif command == "carte":
            show_map(player)
        elif command == "aide":
            show_help()
        elif command == "quitter":
            print("Tu quittes la partie.")
            running = False
        else:
            print("Impossible. Tape 'aide' pour voir les commandes.")




  