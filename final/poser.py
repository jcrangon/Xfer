import sys
from indexer import charger_index
from ollama_api import embed, chat
from simulation import embed_sim, chat_sim
from rag import demander

simulation = '--simulation' in sys.argv
encoder = embed_sim if simulation else embed
generer = chat_sim if simulation else lambda p: chat(p, fmt='json')['response']
print('Mode :', 'SIMULATION' if simulation else 'OLLAMA')
question = ' '.join(a for a in sys.argv[1:] if a != '--simulation')
resultat = demander(question, charger_index(encoder), encoder, generer)
print('Réponse :', resultat['answer'])
print('Citations :', resultat['citations'])
for f in resultat['sources']:
    print(f['id'], round(f['score'], 3), f['text'])
