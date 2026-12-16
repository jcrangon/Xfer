import json, urllib.request, sys, os, urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '07_llm'))
from demo import api, generate

def api(path, payload):
    url = os.getenv('OLLAMA_URL', 'http://localhost:11434') + path
    req = urllib.request.Request(url, json.dumps(payload).encode(),
                                 {'Content-Type':'application/json'})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)

def generate(prompt, temperature=0.2, fmt=None):
    body = {'model':'qwen2.5:1.5b', 'prompt':prompt, 'stream':False,
            'options':{'temperature':temperature,'num_predict':300}}
    if fmt is not None:
        body['format'] = fmt
    return api('/api/generate', body)

def db(method,path,body):
    req=urllib.request.Request('http://127.0.0.1:6333'+path,
        json.dumps(body).encode(), {'Content-Type':'application/json'}, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)
texts=['D1: Le congé fictif est de 25 jours.', 'D2: Le badge ouvre la porte.']
question='Combien de jours de congé ?'
v=api('/api/embed',{'model':'nomic-embed-text','input':texts+[question]})['embeddings']
name='j1_demo_'+str(len(v[0]))
base='/collections/'+name
try:
    db('PUT',base,{'vectors':{'size':len(v[0]),'distance':'Cosine'}})
except urllib.error.HTTPError as e:
    if e.code != 409: raise
print(db('PUT',base+'/points?wait=true',{'points':[
    {'id':i+1,'vector':vec,'payload':{'texte':t}}
    for i,(vec,t) in enumerate(zip(v,texts))]}))
r=db('POST',base+'/points/search',{'vector':v[-1],'limit':2,'with_payload':True})
for hit in r['result']: print(hit['score'],hit['payload'])
context=r['result'][0]['payload']['texte']
print(generate('Réponds uniquement avec cet extrait, cite son ID. '+context+' Question: '+question)['response'])
