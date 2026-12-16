import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '07_llm'))
from demo import generate
for temperature in [0, .8, .8]:
    print(temperature, generate('Propose un titre de musée imaginaire en cinq mots.',temperature)['response'])
