import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '07_llm'))
from demo import api
texts = ['Le vélo avance grâce aux pédales.',
         'Le train dessert des gares.', 'Une recette de légumes.',
         'search_query:Comment se déplacer ?']
vectors = api('/api/embed', {'model':'nomic-embed-text', 'input':texts})['embeddings']

def cosine(a,b):
    return sum(x*y for x,y in zip(a,b))/(math.hypot(*a)*math.hypot(*b))
print('Dimensions:', len(vectors[0]))
print('Vectors:', len(vectors))

for score, text in sorted([(cosine(vectors[-1],v),t) for v,t in zip(vectors[:-1],texts)], reverse=True):
    print(round(score,4), text)
