# Projection simplifiée : on retire la troisième coordonnée.
# Ce n'est pas une PCA ni un embedding réel.
points = {'A': [1, 2, 0], 'B': [1, 2, 9], 'C': [3, 1, 0]}
for nom, vecteur in points.items():
    print(nom, vecteur, '=>', vecteur[:2])
