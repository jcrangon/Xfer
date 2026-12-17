from demos.ollama_api import chat

r = chat('Complète en une phrase : Le badge sert à')
print('Texte :', r['response'])
print('Tokens entrée :', r.get('prompt_eval_count'))
print('Tokens sortie :', r.get('eval_count'))
