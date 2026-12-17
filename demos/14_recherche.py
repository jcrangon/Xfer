from importlib import import_module
cosine = import_module('demos.13_cosinus').cosine

# Coordonnées inventées : elles ne viennent pas d'Ollama.
question = [1, 0]
docs = [('carte d’accès', [0.9, 0.1]),
        ('badge', [0.8, 0.2]), ('sonde', [0, 1])]
print('Lexical :', [t for t, v in docs if 'badge' in t])
classement = sorted([(cosine(question, v), t) for t, v in docs],
                    reverse=True)
for score, texte in classement[:2]:
    print('Vectoriel :', texte, round(score, 3))
