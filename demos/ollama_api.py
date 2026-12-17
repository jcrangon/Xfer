import json
from urllib.request import (Request, build_opener,
                            ProxyHandler, HTTPRedirectHandler)

CHAT = 'qwen2.5:1.5b'
EMBED = 'nomic-embed-text'
BASE = 'http://127.0.0.1:11434'

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

# Pas de proxy ni de redirection vers un autre serveur.
http = build_opener(ProxyHandler({}), NoRedirect())

def api(path, body=None):
    data = None if body is None else json.dumps(body).encode()
    req = Request(BASE + path, data=data,
                  headers={'Content-Type': 'application/json'})
    with http.open(req, timeout=180) as response:
        return json.load(response)

def chat(prompt, temperature=0.1, top_p=0.9, fmt=None):
    body = {'model': CHAT, 'prompt': prompt, 'stream': False,
            'options': {'temperature': temperature,
                        'top_p': top_p, 'num_predict': 200}}
    if fmt is not None:
        body['format'] = fmt
    return api('/api/generate', body)

def embed(text):
    result = api('/api/embed', {'model': EMBED, 'input': text})
    return result['embeddings'][0]
