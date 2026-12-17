from demos.ollama_api import chat

prompt = 'Propose un nom court pour un assistant documentaire.'
for temperature, top_p in [(0.1, 0.9), (1.0, 0.9), (1.0, 0.4)]:
    print('temperature =', temperature, 'top_p =', top_p)
    for _ in range(2):
        print(chat(prompt, temperature, top_p)['response'])
