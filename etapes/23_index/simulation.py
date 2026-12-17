# SIMULATION : quelques mots déclenchent des vecteurs inventés.
# Ce fichier ne contient aucun modèle d'intelligence artificielle.
import unicodedata

def normaliser(texte):
    return ''.join(c for c in unicodedata.normalize('NFD', texte.lower())
                   if unicodedata.category(c) != 'Mn')

def embed_sim(texte):
    t = normaliser(texte)
    familles = [('accueil', 'badge', 'collaborateur'),
                ('securite', 'distant', 'documents internes', 'autorisation'),
                ('support', 'demande ordinaire', 'retour', 'incidents')]
    v = [sum(m in t for m in famille) for famille in familles]
    return v + [0] if any(v) else [0, 0, 0, 1]

def chat_sim(prompt):
    # Réponses fabriquées par le formateur pour les tests seulement.
    import json
    question = normaliser(prompt.rsplit('Question : ', 1)[-1])
    if ('accueil' in question and 'trois jours ouvrés' in prompt
            and 'accueil.txt#1' in prompt):
        return json.dumps({'answer': 'Trois jours ouvrés.',
                           'citations': ['accueil.txt#1']})
    if ('demande ordinaire' in question and 'deux jours ouvrés' in prompt
            and 'support.txt#1' in prompt):
        return json.dumps({'answer': 'Deux jours ouvrés.',
                           'citations': ['support.txt#1']})
    return json.dumps({'answer': None, 'citations': []})
