from demos.ollama_api import embed

for texte in ['refaire mon badge', 'remplacer une carte d’accès',
              'régler une sonde']:
    v = embed(texte)
    print(texte, '| dimensions :', len(v), '| début :', v[:3])
