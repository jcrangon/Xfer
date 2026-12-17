from urllib.request import urlopen
from urllib.error import HTTPError, URLError
import sys

for url in sys.argv[1:]:
    try:
        with urlopen(url, timeout=5) as response:
            print(response.status, url)
            print(response.read().decode('utf-8'))
    except HTTPError as error:
        print(error.code, url)
    except URLError:
        print('Serveur inaccessible', url)
