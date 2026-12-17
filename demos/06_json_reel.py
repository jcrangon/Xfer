from demos.ollama_api import chat
from importlib import import_module
lire = import_module('demos.06_json').lire

prompt = ('La sonde P8 a été remplacée, aucune heure indiquée. '
          'Retourne id, type (capteur ou réseau), heure (null si absente).')
r = chat(prompt, fmt='json')
print('Texte reçu :', r['response'])
try:
    print('Objet accepté :', lire(r['response']))
except ValueError as e:
    print('REFUS :', e)
