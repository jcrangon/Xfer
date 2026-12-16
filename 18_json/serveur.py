import json
import sys
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '07_llm'))
from demo import generate

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_POST(self):
        try:
            if self.path != '/api/page':
                self.send_error(404)
                return
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 4096:
                raise ValueError('Taille de requête invalide')
            prompt = json.loads(self.rfile.read(size))['prompt']
            if not isinstance(prompt, str) or not 8 <= len(prompt.strip()) <= 160:
                raise ValueError('Sujet : 8 à 160 caractères')
            instruction = ('Crée une maquette fictive en français. '
                'JSON avec titre, introduction, sections : exactement '
                '3 objets titre et texte. Chaque chaîne : 1 à 250 caractères. '
                'Sujet : ' + prompt)
            result = json.loads(generate(instruction, fmt='json')['response'])
            self.reply(200, result)
        except Exception as error:
            self.reply(502, {'error': str(error)})

    def reply(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    print('Serveur : http://127.0.0.1:8080', flush=True)
    ThreadingHTTPServer(('127.0.0.1', 8080), Handler).serve_forever()
