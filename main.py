from exploration import start_game


def show_menu():
    print()
    print("===== LE MANOIR HANTÉ =====")
    print("1. Nouvelle partie")
    print("2. Crédits")
    print("3. Quitter")


def show_credits():
    print()
    print("========== CRÉDITS ==========")
    print("Projet Python - Le Manoir Hanté")
    print()
    print("Issa Coulibaly : menu et exploration (main.py, exploration.py)")
    print("NOM DU BINÔME : données, joueur et fantômes (donnees.py, outils.py, joueur.py, fantome.py)")
    print("=============================")


def main():
    running = True
    while running:
        show_menu()
        choice = input("> ")

        if choice == "1":
            name = input("Entre ton nom : ")
            start_game(name)
        elif choice == "2":
            show_credits()
        elif choice == "3":
            print("Au revoir !")
            running = False
        else:
            print("Choix invalide : tape 1, 2 ou 3.")

main()