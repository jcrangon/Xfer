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

if __name__ == '__main__':
    for a, b in [([1,0],[1,0]), ([1,0],[0,1]),
                 ([1,0],[-1,0]), ([3,0],[2,0]), ([0,0],[2,0])]:
        print(a, b, '=>', cosine(a,b))
