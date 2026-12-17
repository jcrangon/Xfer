from pathlib import Path
import sys
from texte import lire_corpus
from ollama_api import embed
from simulation import embed_sim

def construire_index(fragments, encoder):
    index = []
    for fragment in fragments:
        vecteur = encoder(fragment['text'])
        if not vecteur:
            raise ValueError('Vecteur vide')
        index.append({**fragment, 'embedding': vecteur})
    return index

def charger_index(encoder):
    root = Path(__file__).resolve().parent
    fragments = lire_corpus(root / 'corpus')
    if not fragments:
        raise ValueError('Corpus vide')
    return construire_index(fragments, encoder)

if __name__ == '__main__':
    simulation = '--simulation' in sys.argv
    print('Mode :', 'SIMULATION' if simulation else 'OLLAMA')
    index = charger_index(embed_sim if simulation else embed)
    for f in index:
        print(f['id'], '| dimensions :', len(f['embedding']),
              '| début :', f['embedding'][:3])
    print('Index :', len(index), 'fragments en mémoire')
