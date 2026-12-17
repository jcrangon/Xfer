import sys
from config import TOP_K, SEUIL
from indexer import charger_index
from ollama_api import embed
from simulation import embed_sim
from vecteurs import classer

encoder = embed_sim if '--simulation' in sys.argv else embed
print('Mode :', 'SIMULATION' if encoder == embed_sim else 'OLLAMA')
index = charger_index(encoder)
for q in ["Combien dure l'accueil ?",
          'Quel délai pour une demande ordinaire ?',
          'Peut-on envoyer les documents internes à une IA distante ?',
          'Quel est le menu de la cantine ?']:
    print('\nQuestion :', q)
    for f in classer(index, encoder(q), TOP_K):
        print(f['id'], round(f['score'], 3),
              'retenu' if f['score'] >= SEUIL else 'écarté')
