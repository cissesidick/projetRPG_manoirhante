# Le Manoir Hanté

Petit jeu d'aventure en mode texte, écrit en Python dans le cadre du cours de Python (HETIC, prépa).

Tu es enfermé dans un manoir hanté. Explore les pièces, trouve les clés, affronte les fantômes et bats le Maître du manoir pour sortir… avant de t'évanouir de peur.

## Lancer le jeu

Il faut Python 3 (aucune bibliothèque à installer).

```bash
python main.py
```

Au menu :

1. Nouvelle partie
2. Crédits
3. Quitter

## But du jeu

- Tu commences dans le **hall** avec une **Bougie**.
- La sortie est le **vestibule**, mais il est fermé à clé et gardé par **le Maître du manoir** (le boss).
- Ta **peur** monte quand les fantômes t'attaquent. Si elle atteint **100**, tu t'évanouis : c'est perdu.
- Bats le boss pour gagner.

## Le manoir

| Étage | Pièces |
|---|---|
| Premier étage | couloir, chambre |
| Rez-de-chaussée | hall, salon, cuisine, garage, vestibule |
| Sous-sol | chaufferie, cave |

Certaines pièces sont fermées à clé (la cave, la chambre et le vestibule). Il faut d'abord trouver la bonne clé en fouillant les autres pièces.

## Commandes d'exploration

| Commande | Effet |
|---|---|
| `nom d'une pièce` (ex. `salon`) | aller dans une pièce du même étage |
| `monter` / `descendre` | changer d'étage |
| `fouiller` | chercher un objet dans la pièce |
| `inventaire` | voir tes objets |
| `stats` | voir ta peur, ton niveau, ton XP, ton attaque et ta défense |
| `carte` | afficher le plan du manoir |
| `aide` | rappeler les commandes |
| `quitter` | quitter la partie |

## Les combats

En entrant dans une pièce, tu as **40 % de chances** de croiser un fantôme. Pendant un combat, tu choisis :

| Action | Effet |
|---|---|
| `attaquer` | tu frappes le fantôme (ton attaque moins sa défense) |
| `bougie` | grosse attaque de lumière (30 dégâts), utilise une Bougie |
| `tisane` | ta peur baisse de 30, utilise une Tisane |
| `fuir` | tu t'enfuis dans la pièce d'où tu viens |

Après ton action, si le fantôme est encore là, il te fait peur.
Chaque fantôme vaincu te donne de l'**XP**.

Les fantômes :

- **Petit esprit** (niveau 1)
- **Spectre hurlant** (niveau 2)
- **Dame blanche** (niveau 3)
- **Le Maître du manoir** (boss, niveau 4), dans le vestibule

Astuce : le **hall** est un endroit sûr, ta peur y baisse un peu à chaque passage.

## Organisation des fichiers

| Fichier | Rôle |
|---|---|
| `main.py` | menu principal, point d'entrée du jeu |
| `exploration.py` | carte, déplacements, fouille et boucle de jeu |
| `fantome.py` | fantômes, boss et combats |
| `joueur.py` | création du joueur, peur, inventaire, rang final |
| `donnees.py` | toutes les données du jeu (pièces, fantômes, boss, réglages) |
| `outils.py` | petites fonctions utiles (tirage au hasard, choix, portes, objets) |

## Équipe

- **Issa Coulibaly** : menu et exploration (`main.py`, `exploration.py`)
- **Sidick Cissé** : données, joueur et fantômes (`donnees.py`, `outils.py`, `joueur.py`, `fantome.py`)
