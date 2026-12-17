import json

def lire(raw):
    obj = json.loads(raw)
    if not isinstance(obj, dict):
        raise ValueError('Objet attendu')
    if not isinstance(obj.get('id'), str) or not obj['id'].strip():
        raise ValueError('id absent')
    if obj.get('type') not in ['capteur', 'réseau']:
        raise ValueError('Type inconnu')
    if 'heure' not in obj or (obj['heure'] is not None
                            and not isinstance(obj['heure'], str)):
        raise ValueError('Heure incorrecte')
    return obj

if __name__ == '__main__':
    exemples = [
        '{"id":"P8","type":"capteur","heure":null}',
        '{"id":"P8","type":"moteur","heure":null}',
        '{"id":"","type":"capteur","heure":null}',
        'Voici le résultat'
    ]
    for raw in exemples:
        try:
            print('OK :', lire(raw))
        except ValueError as e:
            print('REFUS :', e)
