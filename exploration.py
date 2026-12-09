import random
from donnees import GHOSTS, BOSS
from fantome import fight

FLOORS = ["Sous-sol", "Rez-de-chaussée", "Premier étage"]

MAP = [
    ["chaufferie", "cave"],
    ["hall", "salon", "cuisine", "garage", "vestibule"],
    ["couloir", "chambre"]
]

ROOM_TEXT = {
    "chaufferie": "Une vieille chaudière gronde dans le noir.",
    "cave": "Il fait noir et humide. Quelque chose respire dans le coin.",
    "hall": "Un grand hall poussiéreux. La porte d'entrée s'est refermée derrière toi.",
    "salon": "Des fauteuils couverts de draps blancs. Une horloge s'est arrêtée à minuit.",
    "cuisine": "Une odeur de soupe froide. Les casseroles bougent encore.",
    "garage": "Une vieille voiture couverte de toiles d'araignée.",
    "vestibule": "La grande porte de sortie est là... mais le Spectre du Maître la garde !",
    "couloir": "Un long couloir. Les portraits te suivent du regard.",
    "chambre": "Un lit à baldaquin. Le rideau bouge tout seul."
}

ROOM_KEY = {
    "cave": "Clé de la cave",
    "chambre": "Clé de la chambre",
    "vestibule": "Clé de la grande porte"
}

ROOM_ITEM = {
    "salon": "Amulette",
    "cuisine": "Tisane",
    "garage": "Clé de la cave",
    "cave": "Clé de la chambre",
    "chambre": "Clé de la grande porte"
}

GHOST_CHANCE = 40
HALL_CALM = 10


def new_player(name):
    player = {
        "name": name,
        "room": "hall",
        "floor": 1,
        "last_room": "hall",
        "last_floor": 1,
        "fear": 0,
        "attack": 10,
        "defense": 5,
        "level": 1,
        "xp": 0,
        "bag": ["Bougie"],
        "searched": []
    }
    return player


def new_ghost(model):
    ghost = {
        "name": model["name"],
        "level": model["level"],
        "hp": model["hp"],
        "attack": model["attack"],
        "defense": model["defense"],
        "xp": model["xp"]
    }
    return ghost


def show_room(player):
    print()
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
    print("Commandes : nom d'une pièce, monter, descendre, fouiller,")
    print("            inventaire, stats, carte, aide, quitter")


def show_stats(player):
    print("Peur :", player["fear"], "/ 100")
    print("Niveau :", player["level"], "| XP :", player["xp"])
    print("Attaque :", player["attack"], "| Défense :", player["defense"])


def show_bag(player):
    if len(player["bag"]) == 0:
        print("Ton inventaire est vide.")
    else:
        print("Inventaire :")
        for item in player["bag"]:
            print("-", item)


def search(player):
    room = player["room"]
    if room in ROOM_ITEM and room not in player["searched"]:
        item = ROOM_ITEM[room]
        player["bag"].append(item)
        player["searched"].append(room)
        print("Tu as trouvé :", item, "!")
    else:
        print("Tu fouilles partout... mais tu ne trouves rien.")


def is_locked(player, room):
    if room in ROOM_KEY and ROOM_KEY[room] not in player["bag"]:
        print("La porte est verrouillée. Il te faut :", ROOM_KEY[room])
        return True
    return False


def go_back(player):
    player["room"] = player["last_room"]
    player["floor"] = player["last_floor"]
    print("Tu t'enfuis jusqu'à :", player["room"])


def enter_room(player, room, floor):
    player["last_room"] = player["room"]
    player["last_floor"] = player["floor"]
    player["room"] = room
    player["floor"] = floor
    show_room(player)

    if room == "hall":
        player["fear"] = player["fear"] - HALL_CALM
        if player["fear"] < 0:
            player["fear"] = 0
        print("Tu te sens un peu plus en sécurité ici.")
        return "ok"

    if room == "vestibule":
        result = fight(player, new_ghost(BOSS))
        if result == "run":
            go_back(player)
            return "ok"
        return result

    if random.randint(1, 100) <= GHOST_CHANCE:
        number = random.randint(0, len(GHOSTS) - 1)
        result = fight(player, new_ghost(GHOSTS[number]))
        if result == "lose":
            return "lose"
        if result == "run":
            go_back(player)

    return "ok"


def start_game(name):
    player = new_player(name)
    print("Bienvenue", name, "!")
    show_help()
    show_room(player)

    running = True
    while running:
        command = input("> ")
        state = "ok"

        if command == player["room"]:
            print("Tu es déjà dans cette pièce.")
        elif command in MAP[player["floor"]]:
            if not is_locked(player, command):
                state = enter_room(player, command, player["floor"])
        elif command == "monter" and player["floor"] < 2:
            print("Tu montes l'escalier...")
            floor = player["floor"] + 1
            state = enter_room(player, MAP[floor][0], floor)
        elif command == "monter":
            print("Tu es déjà au dernier étage.")
        elif command == "descendre" and player["floor"] > 0:
            print("Tu descends l'escalier...")
            floor = player["floor"] - 1
            state = enter_room(player, MAP[floor][0], floor)
        elif command == "descendre":
            print("Tu es déjà tout en bas.")
        elif command == "fouiller":
            search(player)
        elif command == "inventaire":
            show_bag(player)
        elif command == "stats":
            show_stats(player)
        elif command == "carte":
            show_map(player)
        elif command == "aide":
            show_help()
        elif command == "quitter":
            print("Tu quittes la partie.")
            running = False
        else:
            print("Impossible. Tape 'aide' pour voir les commandes.")

        if state == "win":
            print("Tu as vaincu le Spectre ! La grande porte s'ouvre... VICTOIRE !")
            running = False
        elif state == "lose":
            print("Tu t'évanouis de peur... GAME OVER.")
            running = False