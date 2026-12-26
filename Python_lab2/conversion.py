# Conversion de températures
print("1. Celsius -> Fahrenheit et Kelvin")
print("2. Fahrenheit -> Celsius et Kelvin")
choix = input("Votre choix (1 ou 2) : ").strip()

if choix not in ("1", "2"):
    print("Erreur : choix invalide.")
else:
    unite = "°C" if choix == "1" else "°F"
    try:
        valeur = float(input(f"Température en {unite} : ").strip().replace(",", "."))
    except ValueError:
        print("Erreur : veuillez saisir un nombre valide.")
    else:
        if choix == "1":
            c = valeur
            f = c * 9 / 5 + 32
        else:
            f = valeur
            c = (f - 32) * 5 / 9
        k = c + 273.15

        if k < 0:
            print("Erreur : température inférieure au zéro absolu.")
        elif choix == "1":
            print(f"{c:.2f}°C = {f:.2f}°F = {k:.2f}K")
        else:
            print(f"{f:.2f}°F = {c:.2f}°C = {k:.2f}K")