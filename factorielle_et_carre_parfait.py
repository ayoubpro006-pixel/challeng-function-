
def factorielle(n):
    resultat = 1
    compteur = 1

    while compteur <= n:
        resultat = resultat * compteur
        compteur = compteur + 1

    return resultat


def est_carre_parfait(nombre):
    compteur = 0

    while compteur * compteur < nombre:
        compteur = compteur + 1

    return compteur * compteur == nombre


print(factorielle(5))
print(factorielle(0))

print(est_carre_parfait(49))
print(est_carre_parfait(50))
print(est_carre_parfait(0))
