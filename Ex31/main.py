def aire_triangle(base, hauteur):
    return base * hauteur / 2

base = float(input("Entrez un nombre à virgule flottante : "))
hauteur = float(input("Entrez un nombre à virgule flottante : "))
print(aire_triangle(base, hauteur))