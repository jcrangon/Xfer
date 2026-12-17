import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from config import PORT
from indexer import charger_index
from ollama_api import embed, chat
from simulation import embed_sim, chat_sim
from rag import demander

ROOT = Path(__file__).resolve().parent
SIM = '--simulation' in sys.argv
ENCODER = embed_sim if SIM else embed
GENERER = chat_sim if SIM else lambda p: chat(p, fmt='json')['response']
MODE = 'simulation' if SIM else 'ollama'

class Handler(BaseHTTPRequestHandler):
    def envoyer(self, code, data, mime='application/json'):
        body = (json.dumps(data, ensure_ascii=False).encode('utf-8')
                if mime == 'application/json' else data)
        self.send_response(code)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/':
            self.envoyer(200, (ROOT/'public/index.html').read_bytes(),
                         'text/html')
        elif self.path == '/api/health':
            self.envoyer(200, {'mode': MODE, 'fragments': len(INDEX)})
        else:
            self.envoyer(404, {'error': 'Route inconnue'})

    def do_POST(self):
        if self.path != '/api/ask':
            return self.envoyer(404, {'error': 'Route inconnue'})
        try:
            taille = int(self.headers.get('Content-Length', '0'))
            if not 0 < taille <= 4096:
                return self.envoyer(413, {'error': 'Taille refusée'})
            obj = json.loads(self.rfile.read(taille))
            q = obj.get('question') if isinstance(obj, dict) else None
            if not isinstance(q, str) or not q.strip() or len(q) > 500:
                return self.envoyer(400, {'error': 'Question invalide'})
        except (ValueError, UnicodeError):
            return self.envoyer(400, {'error': 'JSON invalide'})
        try:
            result = demander(q, INDEX, ENCODER, GENERER)
            result['mode'] = MODE
            self.envoyer(200, result)
        except Exception:
            self.envoyer(502, {'error': 'Modèle local indisponible '
                                         'ou réponse incorrecte'})

if __name__ == '__main__':
    INDEX = charger_index(ENCODER)
    print('Mode :', MODE, '| index :', len(INDEX), 'fragments', flush=True)
    print(f'DocuChat : http://127.0.0.1:{PORT}', flush=True)
    HTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
