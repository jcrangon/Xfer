import json, os, sys, urllib.request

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

if __name__ == '__main__':
    r = generate(' '.join(sys.argv[1:]) or 'Explique une API en une phrase.')
    print(r['response'])
    print('Tokens entrée:', r.get('prompt_eval_count'),
          'sortie:', r.get('eval_count'))
