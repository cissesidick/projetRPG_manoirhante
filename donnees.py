PIECE_DEPART = "hall"
PIECE_SURE = "hall"
PIECE_SORTIE = "vestibule"
PEUR_MAX = 100
CHANCE_FANTOME = 40
PEUR_FUITE = 10
PEUR_CACHETTE_RATEE = 25
CALME_TISANE = 30
CALME_HALL = 5
OBJETS_UTILISABLES = ["Bougie", "Tisane"]

PIECES = {
    "chaufferie": {
        "description": "Une vieille chaudière gronde dans le noir.",
        "sorties": ["hall", "cave"],
        "verrou": None,
        "objet": None,
    },
    "cave": {
        "description": "Il fait noir et humide. Quelque chose respire dans le coin.",
        "sorties": ["chaufferie"],
        "verrou": "Clé de la cave",
        "objet": "Clé de la porte",
    },

    "hall": {
        "description": "L'entrée du manoir. La porte s'est refermée derrière toi... Un escalier monte et descend.",
        "sorties": ["salon", "cuisine", "couloir", "chaufferie"],
        "verrou": None,
        "objet": None,
    },
    "salon": {
        "description": "Des portraits te fixent du regard... leurs yeux bougent.",
        "sorties": ["hall", "vestibule"],
        "verrou": None,
        "objet": "Bougie",
    },
    "cuisine": {
        "description": "Des casseroles s'entrechoquent toutes seules.",
        "sorties": ["hall", "garage"],
        "verrou": None,
        "objet": "Tisane",
    },
    "garage": {
        "description": "Une vieille voiture couverte de poussière.",
        "sorties": ["cuisine"],
        "verrou": None,
        "objet": "Bougie",
    },
    "vestibule": {
        "description": "La grande porte du manoir s'ouvre... L'air frais de la nuit ! Tu es dehors !",
        "sorties": ["salon"],
        "verrou": "Clé de la porte",
        "objet": None,
    },

    "couloir": {
        "description": "Un long couloir. Les tableaux sont tous de travers.",
        "sorties": ["hall", "bibliothèque", "chambre"],
        "verrou": None,
        "objet": None,
    },
    "bibliothèque": {
        "description": "Des livres tombent tout seuls des étagères.",
        "sorties": ["couloir"],
        "verrou": None,
        "objet": "Tisane",
    },
    "chambre": {
        "description": "Un lit à baldaquin. Les rideaux bougent sans vent.",
        "sorties": ["couloir"],
        "verrou": None,
        "objet": "Clé de la cave",
    },
}
FANTOMES = {
    1: {"nom": "Petit esprit", "description": "Une petite lueur qui flotte et ricane.", "peur": 10, "cachette": 70, "bougie": 100},
    2: {"nom": "Spectre hurlant", "description": "Une silhouette grise qui hurle à te glacer le sang.", "peur": 20, "cachette": 50, "bougie": 100},
    3: {"nom": "Dame blanche", "description": "Une femme en robe blanche, les yeux vides, glisse vers toi.", "peur": 30, "cachette": 30, "bougie": 50},
}
NIVEAU_FANTOME_MAX = 3

GHOSTS = [
    {"name": "Petit esprit", "level": 1, "hp": 20, "attack": 8, "defense": 2, "xp": 10},
    {"name": "Spectre hurlant", "level": 2, "hp": 30, "attack": 12, "defense": 4, "xp": 20},
    {"name": "Dame blanche", "level": 3, "hp": 30, "attack": 13, "defense": 4, "xp": 30},
]

BOSS = {
    "nom": "Le maître du manoir",
    "description": "Une immense silhouette sombre avec des yeux rouges brillants. Il te fixe et avance lentement. C'est lui qui garde la sortie",
    "niveau": 4,
    "peur": 50,
    "vie":2,
    "resister": 40,
    "attaque": 10,
    "resister_rage": 50,
    "attaque_rage": 15,
    "phrase_debut": "Tu penses pouvoir sortir d'ici ?",
    "phrase_retour": "Encore toi ? Tu reviens chercher ta défaite ?",
    "phrase_rage": "Assez ! Tu vas le regretter !",
    "phrase_bougie": "Aaargh ! Éloigne cette lumière !",
    "phrase_resiste": "Tu oses me tenir tête ?!",
    "phrase_fuite": "Cours, petit humain... Je t'attendrai ici.",
    "phrase_defaite": "Non... pas maintenant... pas après tant de siècles...",
    "name": "Le maître du manoir",
    "level": 4,
    "hp": 40,
    "attack": 12,
    "defense": 4,
    "xp": 100,
}
PEUR_RESISTANCE_RATEE = 20

RANGS = [
    {"peur_max": 30, "nom": "Chasseur de fantômes", "message": "Tu es sorti sans trembler. Les fantômes ont peur de toi !"},
    {"peur_max": 60, "nom": "Survivant", "message": "Tu as eu peur, mais tu as tenu bon."},
    {"peur_max": 100, "nom": "Miraculé", "message": "Tu étais à deux doigts de t'évanouir... Quelle chance !"},
]