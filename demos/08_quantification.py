# Image pédagogique : arrondir des valeurs, PAS quantifier un vrai LLM.
poids = [0.1234, -0.9876, 0.5555]
print('Avant :', poids)
print('Après :', [round(x, 1) for x in poids])
for bits in [32, 16, 4]:
    print(bits, 'bits :', 1_500_000_000 * bits / 8 / 1e9, 'Go théoriques')
