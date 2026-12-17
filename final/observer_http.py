import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

base = 'http://127.0.0.1:3000'
for q in ["Combien dure l'accueil ?", 'Quel est le menu de la cantine ?',
          '', 'a' * 501]:
    req = Request(base+'/api/ask', json.dumps({'question':q}).encode(),
                  {'Content-Type':'application/json'})
    try:
        with urlopen(req, timeout=240) as r:
            data = json.load(r)
            print(r.status, data['mode'], data['answer'], data['citations'])
    except HTTPError as e:
        print(e.code, json.load(e)['error'])
