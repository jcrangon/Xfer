# Calcul pédagogique sur trois probabilités inventées, pas un LLM.
candidats = [('accéder', 0.6), ('entrer', 0.3), ('dormir', 0.1)]

for temperature in [0.5, 1.0, 2.0]:
    poids = [p ** (1 / temperature) for _, p in candidats]
    total = sum(poids)
    print('Température', temperature,
          [round(p / total, 3) for p in poids])

for top_p in [0.4, 0.9, 1.0]:
    cumul, gardes = 0, []
    for mot, p in candidats:
        gardes.append(mot)
        cumul += p
        if cumul + 1e-12 >= top_p:
            break
    print('top_p', top_p, ':', gardes)
