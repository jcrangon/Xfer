import json
from urllib.request import Request, urlopen

body = {'model': 'qwen2.5:1.5b',
        'prompt': 'Explique une variable Python en une phrase. Fait comme si j\'étais un enfant de 5 ans.',
        'stream': False}
request = Request('http://127.0.0.1:11434/api/generate',
                  data=json.dumps(body).encode(),
                  headers={'Content-Type': 'application/json'})
with urlopen(request, timeout=180) as response:
    data = json.load(response)
print(data['response'])
print('Tokens entrée:', data.get('prompt_eval_count'))
print('Tokens sortie:', data.get('eval_count'))
