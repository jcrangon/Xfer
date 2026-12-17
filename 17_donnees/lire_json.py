from pathlib import Path
import json

chemin = Path(__file__).parent / 'public/data/demo.json'
lot = json.loads(chemin.read_text(encoding='utf-8'))
print('Mode :', lot['mode'])
print('Nombre de nouvelles :', len(lot['items']))
for fiche in lot['items']:
    print(fiche['id'], '|', fiche['categorie'])
