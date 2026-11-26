
'''Ma calculatrice en Python'''

print("================================")
print("       BIENVENUE SUR MA CALCULATRICE")
print("================================")

while True:

    print("\nQue voulez-vous faire ?")
    print("1 - Addition (+)")
    print("2 - Soustraction (-)")
    print("3 - Multiplication (*)")
    print("4 - Division (/)")
    print("5 - Puissance (**)")
    print("6 - Modulo (%)")
    print("0 - Quitter")

    choix = input("\nVotre choix : ").strip()

    # Si l'utilisateur veut arrêter
    if choix == "0":
        print("\nMerci d'avoir utilisé ma calculatrice. À bientôt !")
        break

    # Vérifier si le choix existe
    elif choix not in ["1", "2", "3", "4", "5", "6"]:
        print("Choix incorrect ! Veuillez réessayer.")
        continue

    # Demander le premier nombre
    nombre_valide = False

    while nombre_valide == False:
        try:
            a = float(input("\nEntrez le premier nombre : "))
            nombre_valide = True

        except ValueError:
            print("Ce n'est pas un nombre valide. Essayez encore.")

    # Demander le deuxième nombre
    nombre_valide = False

    while nombre_valide == False:
        try:
            b = float(input("Entrez le deuxième nombre : "))
            nombre_valide = True

        except ValueError:
            print("Ce n'est pas un nombre valide. Essayez encore.")

    # Effectuer l'opération demandée
    try:

        if choix == "1":
            resultat = a + b
            operation = "Addition"

        elif choix == "2":
            resultat = a - b
            operation = "Soustraction"

        elif choix == "3":
            resultat = a * b
            operation = "Multiplication"

        elif choix == "4":
            if b == 0:
                print("Impossible de diviser par zéro !")
                continue

            resultat = a / b
            operation = "Division"

        elif choix == "5":
            resultat = a ** b
            operation = "Puissance"

        elif choix == "6":
            if b == 0:
                print("Impossible de faire un modulo par zéro !")
                continue

            resultat = a % b
            operation = "Modulo"

        # Afficher le résultat
        print("\n========== RÉSULTAT ==========")
        print("Opération :", operation)
        print("Premier nombre :", a)
        print("Deuxième nombre :", b)
        print("Résultat :", resultat)
        print("==============================")

    except OverflowError:
        print("Le résultat est trop grand pour être calculé.")

