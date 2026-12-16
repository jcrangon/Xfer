# On cherche le prix d'une course selon sa distance.
exemples = [(1, 3), (2, 5), (3, 7), (4, 9)]
meilleur = None
for w in range(5):
    for b in range(5):
        erreurs = [(w*x+b-y)**2 for x,y in exemples]
        score = sum(erreurs)
        if meilleur is None or score < meilleur[0]:
            meilleur = (score, w, b)
            print('Nouveau meilleur:', meilleur)
score, w, b = meilleur
print('Prix pour 5 km:', w*5+b)
print('Erreur sur un exemple inédit (6 km, 13 euros):', w*6+b-13)
