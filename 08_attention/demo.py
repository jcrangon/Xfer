import math
# Scores inventés pour illustrer la pondération du contexte.
for phrase, mots, scores in [
    ('La souris mange du fromage', ['souris','mange','fromage'], [1,2,4]),
    ('La souris clique sur une icône', ['souris','clique','icône'], [1,3,4]),
]:
    total = sum(math.exp(s) for s in scores)
    print(phrase)
    for mot, score in zip(mots, scores):
        poids = math.exp(score)/total
        print(mot, round(poids, 3), '#' * round(poids*30))
