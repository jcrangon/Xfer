import os

cle = os.environ.get('PROVIDER_API_KEY')
print('Clé présente :', bool(cle))
print('Aucun appel à un fournisseur.')
