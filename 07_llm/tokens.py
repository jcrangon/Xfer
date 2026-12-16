import re
texte = 'Le café est chaud.'
# Découpage illustratif, PAS le tokenizer d'Ollama.
for morceau in re.findall(r'\w+|[^\w\s]', texte):
    print(repr(morceau), list(morceau.encode('utf-8')))
