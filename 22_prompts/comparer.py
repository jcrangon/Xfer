import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '07_llm'))
from demo import generate
for prompt in ['Calcule le tarif étudiant enfant de 20 euros.',
 'Tarif 20 euros, enfant moins de 12 ans -50%, sinon étudiant -20%. Remises non cumulables. Exemple: 10 ans étudiant = 10 euros. Quel prix pour 11 ans étudiant? Réponds avec un nombre.']:
    print(prompt, '\n', generate(prompt)['response'])
