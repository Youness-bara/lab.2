# Analyse de texte
texte = input("Entrez un mot ou une phrase : ")

print(f"Longueur : {len(texte)}")
print(f"Majuscules : {texte.upper()}")
print(f"Minuscules : {texte.lower()}")
print(f"Inversion : {texte[::-1]}")

# Palindrome : on ignore la casse, les espaces et la ponctuation
# (les accents restent pris en compte)
nettoye = "".join(car for car in texte.lower() if car.isalnum())
if not nettoye:
    print("Palindrome : impossible à déterminer (aucune lettre ni chiffre).")
elif nettoye == nettoye[::-1]:
    print("Palindrome : oui")
else:
    print("Palindrome : non")

# Une chaîne est immuable : upper() crée une NOUVELLE chaîne.
original = texte
texte = texte.upper()  # le nom « texte » est réaffecté
print(f"Original conservé : {original}")
print(f"Variable réaffectée : {texte}")