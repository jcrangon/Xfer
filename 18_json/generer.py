import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '07_llm'))
from demo import generate
sujet=' '.join(sys.argv[1:]) or 'Un musée des inventions imaginaires'
r=generate('Sujet: '+sujet+'. JSON uniquement: titre, introduction, sections (exactement 3 objets titre et texte). Chaque texte fait moins de 100 caractères.',fmt='json')
print(json.dumps(json.loads(r['response']),ensure_ascii=False,indent=2))
