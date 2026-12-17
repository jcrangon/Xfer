from math import sqrt, isfinite

def cosine(a, b):
    if not a or len(a) != len(b):
        raise ValueError('Dimensions incompatibles')
    if not all(isfinite(x) for x in a + b):
        raise ValueError('Nombre non fini')
    produit = sum(x*y for x, y in zip(a, b))
    norme_a = sqrt(sum(x*x for x in a))
    norme_b = sqrt(sum(y*y for y in b))
    if norme_a == 0 or norme_b == 0:
        return 0.0  # Convention du programme : vecteur nul.
    return max(-1.0, min(1.0, produit / (norme_a * norme_b)))


def classer(index, question, k):
    resultats = []
    for f in index:
        score = cosine(question, f['embedding'])
        resultats.append({**f, 'score': score})
    return sorted(resultats, key=lambda x: x['score'],
                  reverse=True)[:k]
