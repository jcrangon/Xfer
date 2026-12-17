
import json
from pathlib import Path

chemin = Path(__file__).parent / "data/demo.json"
lot = json.loads(chemin.read_text(encoding="utf-8"))
print('Nombre de nouvelles: ', len(lot))
for fiche in lot:
    print('ID: ', fiche['id'])
    print('Titre: ', fiche['titre'])
    print('Résumé: ', fiche['resume'])
    print('Date de publication: ', fiche['datePublication'])
    print('Catégorie: ', fiche['categorie'])
    print('Source: ', fiche['source'])
    print('URL: ', fiche['url'])
    print()