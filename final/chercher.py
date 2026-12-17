import sys
from config import TOP_K, SEUIL
from indexer import charger_index
from ollama_api import embed
from simulation import embed_sim
from vecteurs import classer

if __name__ == '__main__':
    simulation = '--simulation' in sys.argv
    encoder = embed_sim if simulation else embed
    print('Mode :', 'SIMULATION' if simulation else 'OLLAMA')
    index = charger_index(encoder)
    questions = [a for a in sys.argv[1:] if a != '--simulation']
    question = ' '.join(questions) or "Combien dure l'accueil ?"
    print('Question :', question)
    for f in classer(index, encoder(question), TOP_K):
        print(f['id'], round(f['score'], 3),
              'retenu' if f['score'] >= SEUIL else 'écarté')
        print(f['text'])
