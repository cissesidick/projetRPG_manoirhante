PIECE_DEPART = "Hall"
PIECE_SURE = "Hall"
PIECE_SORTIE = "Vestibule"
PEUR_MAX = 100
CHANCE_FANTOME = 40
PEUR_FUITE = 10
PEUR_CACHETTE_RATEE = 25
CALME_TISANE = 30
CALME_HALL = 5
OBJETS_UTILISABLES = ["Bougie", "Tisane"]

PIECES = {
    "Chaufferie": {
        "description": "Une vieille chaudière gronde dans le noir.",
        "sorties": ["Hall", "Cave"],
        "verrou": None,
        "objet": None,
    },
    "Cave": {
        "description": "Il fait noir et humide. Quelque chose respire dans le coin.",
        "sorties": ["Chaufferie"],
        "verrou": "Clé de la cave",
        "objet": "Clé de la porte",
    },

    "Hall": {
        "description": "L'entrée du manoir. La porte s'est refermée derrière toi... Un escalier monte et descend.",
        "sorties": ["Salon", "Cuisine", "Couloir", "Chaufferie"],
        "verrou": None,
        "objet": None,
    },
    "Salon": {
        "description": "Des portraits te fixent du regard... leurs yeux bougent.",
        "sorties": ["Hall", "Vestibule"],
        "verrou": None,
        "objet": "Bougie",
    },
    "Cuisine": {
        "description": "Des casseroles s'entrechoquent toutes seules.",
        "sorties": ["Hall", "Garage"],
        "verrou": None,
        "objet": "Tisane",
    },
    "Garage": {
        "description": "Une vieille voiture couverte de poussière.",
        "sorties": ["Cuisine"],
        "verrou": None,
        "objet": "Bougie",
    },
    "Vestibule": {
        "description": "La grande porte du manoir s'ouvre... L'air frais de la nuit ! Tu es dehors !",
        "sorties": ["Salon"],
        "verrou": "Clé de la porte",
        "objet": None,
    },

    "Couloir": {
        "description": "Un long couloir. Les tableaux sont tous de travers.",
        "sorties": ["Hall", "Bibliothèque", "Chambre"],
        "verrou": None,
        "objet": None,
    },
    "Bibliothèque": {
        "description": "Des livres tombent tout seuls des étagères.",
        "sorties": ["Couloir"],
        "verrou": None,
        "objet": "Tisane",
    },
    "Chambre": {
        "description": "Un lit à baldaquin. Les rideaux bougent sans vent.",
        "sorties": ["Couloir"],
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
}
PEUR_RESISTANCE_RATEE = 20

RANGS = [
    {"peur_max": 30, "nom": "Chasseur de fantômes", "message": "Tu es sorti sans trembler. Les fantômes ont peur de toi !"},
    {"peur_max": 60, "nom": "Survivant", "message": "Tu as eu peur, mais tu as tenu bon."},
    {"peur_max": 100, "nom": "Miraculé", "message": "Tu étais à deux doigts de t'évanouir... Quelle chance !"},
]