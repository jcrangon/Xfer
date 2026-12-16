from urllib.request import urlopen

for url in ['http://127.0.0.1:11434/api/tags',
            'http://127.0.0.1:6333/']:
    with urlopen(url, timeout=10) as response:
        print(response.read().decode())
