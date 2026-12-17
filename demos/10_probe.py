from demos.ollama_api import api, chat, embed

print('Modèles :', [m['name'] for m in api('/api/tags')['models']])
r = chat('Écris seulement : test local OK')
print('Réponse :', r['response'])
v = embed('accueil des nouveaux collaborateurs')
print('Dimensions :', len(v))
print('Trois premières valeurs :', v[:3])
