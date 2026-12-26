# Mini-calculatrice
saisie_a = input("Premier nombre : ").strip().replace(",", ".")
saisie_b = input("Deuxième nombre : ").strip().replace(",", ".")

try:
    a = float(saisie_a)
    b = float(saisie_b)
except ValueError:
    print("Erreur : veuillez saisir des nombres valides.")
else:
    operateur = input("Opération (+, -, *, /) : ").strip()
    resultat = None

    if operateur == "+":
        resultat = a + b
    elif operateur == "-":
        resultat = a - b
    elif operateur == "*":
        resultat = a * b
    elif operateur == "/":
        if b == 0:
            print("Erreur : division par zéro impossible.")
        else:
            resultat = a / b
    else:
        print("Erreur : opérateur invalide.")

    if resultat is not None:
        print(f"{saisie_a} {operateur} {saisie_b} = {resultat}")