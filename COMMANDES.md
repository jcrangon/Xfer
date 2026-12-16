# Commandes chronologiques — V4
Depuis la racine du ZIP extrait. Python et Node natifs. Les commandes sont communes à PowerShell et Linux ; remplacer python par python3 si nécessaire.

## J1 — Comprendre l’IA en la manipulant | V4


## Avant la séance — installation sur le poste formateur

```sh
python --version
node --version
git --version
docker version
docker compose version
```

```sh
docker compose config
docker compose pull
docker compose up -d
docker compose ps
docker compose exec ollama ollama pull qwen2.5:1.5b
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama list
```

```sh
python 00_verifier.py
```


## 01 | 09:00–09:05 — Les trois journées


## 02 | 09:05–09:12 — Un assistant peut se tromper

```sh
python 04_regles/remise.py
```

```sh
python 04_regles/remise_corrige.py
```


## 03 | 09:12–09:20 — Positionnement initial


## 04 | 09:20–09:32 — IA symbolique

```sh
python 04_regles/demo.py
```


## 05 | 09:32–09:44 — Machine learning et deep learning

```sh
python 05_apprentissage/demo.py
```

```sh
python 05_apprentissage/neurone.py
```


## 06 | 09:44–10:05 — Choisir la bonne approche


## 07 | 10:05–10:17 — NLP, GPT et tokens

```sh
python 07_llm/tokens.py
```

```sh
python 07_llm/premier.py
```


## 08 | 10:17–10:25 — Transformer et attention

```sh
python 08_attention/demo.py
```


## 09 | 10:25–10:30 — Architecture web et IA


## 10 | 10:45–11:02 — Embeddings et similarité

```sh
python 10_vecteurs/synthetiques.py
```

```sh
python 10_vecteurs/reels.py
```


## 11 | 11:02–11:25 — Qdrant, GGUF et SaaS

```sh
python 11_qdrant/demo.py
```


## 12 | 11:25–11:35 — TP Sudoku : comprendre les règles


## 13 | 11:35–12:10 — TP Sudoku : coder avec un assistant

```sh
node --test 13_sudoku_depart/sudoku.test.mjs
```

```sh
docker compose exec ollama ollama run qwen2.5:1.5b
```

```sh
node --test 13b_sudoku_validation/sudoku.test.mjs
```


## 14 | 12:10–12:30 — Correction Sudoku

```sh
node --test 14_sudoku_corrige/sudoku.test.mjs
node 14_sudoku_corrige/sudoku.mjs
```


## 15 | 13:30–13:42 — Préparer GitHub Copilot


## 16 | 13:42–14:00 — Chat et édition dans un fichier

```sh
node --test 16_billetterie_depart/billetterie.test.mjs
```


## 17 | 14:00–14:15 — Lire et appeler la fonction

```sh
node --test 17_billetterie_corrige/billetterie.test.mjs
node --input-type=module -e "import {calculerPrixBillet} from './17_billetterie_corrige/billetterie.mjs'; console.log(calculerPrixBillet(20,10,true))"
```

```sh
git diff --no-index 16_billetterie_depart/billetterie.mjs 17_billetterie_corrige/billetterie.mjs
```


## 18 | 14:15–14:27 — TP générateur de pages : du texte au JSON

```sh
python 18_json/generer.py "Un musée des inventions imaginaires"
```

```sh
python 18_json/serveur.py
```


## 19 | 14:27–14:48 — TP : construire l’affichage

```sh
node --test 19_pages_depart/logic.test.mjs
```


## 20 | 14:48–15:00 — Correction du générateur

```sh
node --test 20_pages_corrige/logic.test.mjs
```


## 21 | 15:00–15:15 — Écrire une demande précise


## 22 | 15:15–15:30 — Rôle, exemples et format

```sh
python 22_prompts/comparer.py
```


## 23 | 15:45–16:00 — Modifier sans tout réécrire


## 24 | 16:00–16:15 — Comparer les réponses et découper le travail

```sh
python 24_comparaison/demo.py
```


## 25 | 16:15–16:35 — TP Bonnes Nouvelles : définir le besoin


## 26 | 16:35–16:55 — Décrire les cas que nous testerons demain


## 27 | 16:55–17:05 — Correction de la spécification


## 28 | 17:05–17:18 — Revue croisée


## 29 | 17:18–17:30 — Bilan et préparation J2

```sh
docker compose stop
```
