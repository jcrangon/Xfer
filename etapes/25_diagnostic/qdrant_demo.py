# Facultatif : même index, stocké dans une collection Qdrant dédiée.
import json
from uuid import uuid4
from urllib.request import Request
from ollama_api import http, embed
from indexer import charger_index

BASE = 'http://127.0.0.1:6333'

def db(method, path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = Request(BASE + path, data=data, method=method,
                  headers={'Content-Type': 'application/json'})
    with http.open(req, timeout=30) as r:
        return json.load(r)

index = charger_index(embed)
name = 'j3_demo_' + uuid4().hex[:8]
path = '/collections/' + name
size = len(index[0]['embedding'])
db('PUT', path, {'vectors': {'size': size, 'distance': 'Cosine'}})
points = [{'id': i+1, 'vector': f['embedding'],
           'payload': {'id': f['id'], 'text': f['text']}}
          for i, f in enumerate(index)]
db('PUT', path + '/points?wait=true', {'points': points})
r = db('POST', path + '/points/query', {
    'query': embed("Combien dure l'accueil ?"),
    'limit': 3, 'with_payload': True})
print('Collection :', name, '| points :', len(points))
for hit in r['result']['points']:
    print(hit['payload']['id'], round(hit['score'], 3))
