from pathlib import Path
from config import CHAT, EMBED, TOP_K, SEUIL

root = Path(__file__).resolve().parent
print('Chat :', CHAT)
print('Embedding :', EMBED)
print('Top-k :', TOP_K, '| seuil :', SEUIL)
print('Documents :', len(list((root / 'corpus').glob('*.txt'))))
assert 0 <= SEUIL <= 1 and TOP_K > 0
print('Configuration OK (sans appel au modèle)')
