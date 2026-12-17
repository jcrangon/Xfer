from rag import demander
import json

index = [{'id':'accueil.txt#1', 'source':'accueil.txt',
          'text':'Trois jours ouvrés.', 'embedding':[1,0]}]

def generation_interdite(prompt):
    raise AssertionError('La génération ne doit pas être appelée')

r = demander('menu ?', index, lambda t:[0,1], generation_interdite)
print('Aucun passage :', r['answer'], '| sources :', len(r['sources']))
r = demander('menu ?', index, lambda t:[1,0],
             lambda p: json.dumps({'answer':None,'citations':[]}))
print('Passage mais pas de réponse :', r['answer'],
      '| sources :', len(r['sources']))
try:
    demander('durée ?', index, lambda t:[1,0],
             lambda p: '{"answer":"5 jours","citations":["faux"]}')
except ValueError as e:
    print('REFUS :', e)
