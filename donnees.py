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
