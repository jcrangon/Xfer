import json

exemples = ['{"items": []}', '{"items": null}', 'pas du JSON']
for texte in exemples:
    print('Reçu :', texte)
    try:
        data = json.loads(texte)
        if isinstance(data.get('items'), list):
            print('Liste valide :', len(data['items']), 'élément(s)')
        else:
            print('Erreur : items doit être une liste')
    except json.JSONDecodeError:
        print('Erreur : texte JSON illisible')
