from pathlib import Path

def decouper(nom, texte, taille=60, chevauchement=12):
    if not 0 <= chevauchement < taille:
        raise ValueError('Taille ou chevauchement incorrect')
    mots = texte.split()
    morceaux = []
    debut = 0
    while debut < len(mots):
        fin = min(debut + taille, len(mots))
        morceaux.append({'id': f'{nom}#{len(morceaux)+1}',
                         'source': nom,
                         'text': ' '.join(mots[debut:fin])})
        if fin == len(mots):
            break
        debut = fin - chevauchement
    return morceaux

def lire_corpus(dossier):
    fragments = []
    for fichier in sorted(Path(dossier).glob('*.txt')):
        if fichier.is_symlink() or not fichier.is_file():
            continue
        fragments += decouper(fichier.name,
                              fichier.read_text(encoding='utf-8'))
    return fragments

if __name__ == '__main__':
    for f in decouper('exemple.txt', 'un deux trois quatre cinq six', 4, 2):
        print(f['id'], ':', f['text'])
    root = Path(__file__).resolve().parent
    fragments = lire_corpus(root / 'corpus')
    for f in fragments:
        print(f['id'], '| mots :', len(f['text'].split()),
              '| début :', f['text'][:45])
    print('Total :', len(fragments))
