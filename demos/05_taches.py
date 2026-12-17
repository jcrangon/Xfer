from demos.ollama_api import chat

note = ('Le capteur A12 ne publie plus de mesure depuis 14 h ; '
        'le technicien a changé la batterie.')
for tache in [
    'Résume en une phrase.',
    'Classe dans une seule catégorie : énergie, réseau, capteur.',
    'Extrais id, heure, action, date ; date=null si absente.'
]:
    print(tache)
    print(chat(tache + '\nTexte : ' + note)['response'])
