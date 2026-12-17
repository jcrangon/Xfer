from urllib.request import urlopen
import json

url = 'http://127.0.0.1:3030/api/nouvelles'
with urlopen(url, timeout=5) as reponse:
    lot = json.load(reponse)
    print('HTTP :', reponse.status)
    print('Mode :', lot['mode'])
    print('Nombre de nouvelles :', len(lot['items']))
