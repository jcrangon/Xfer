# J3 V2 — commandes chronologiques
Depuis la racine J3_IA_V2. Python natif ; sur Linux, remplacer python par python3 si nécessaire. Les explications intégrales sont dans la conduite.

## Préparation
PowerShell et Linux :
```sh
python --version
docker version
docker compose version
```

## Préparation
PowerShell et Linux :
```sh
docker compose -p j1_ia_v4 config
docker compose -p j1_ia_v4 up -d
docker compose -p j1_ia_v4 ps
```

## Préparation
PowerShell et Linux :
```sh
docker compose -p j1_ia_v4 exec ollama ollama list
```

## Préparation
PowerShell et Linux :
```sh
docker compose -p j1_ia_v4 exec ollama ollama pull qwen2.5:1.5b
docker compose -p j1_ia_v4 exec ollama ollama pull nomic-embed-text
```

## Préparation
PowerShell et Linux :
```sh
python -m demos.10_probe
```

## Slide 03
PowerShell et Linux :
```sh
python -m demos.03_tokens
```

## Slide 04
PowerShell et Linux :
```sh
python -m demos.04_distribution
```

## Slide 04
PowerShell et Linux :
```sh
python -m demos.04_temperature
```

## Slide 05
PowerShell et Linux :
```sh
python -m demos.05_taches
```

## Slide 06
PowerShell et Linux :
```sh
python -m demos.06_json
```

## Slide 06
PowerShell et Linux :
```sh
python -m demos.06_json_reel
```

## Slide 08
PowerShell et Linux :
```sh
python -m demos.08_quantification
```

## Slide 09
PowerShell et Linux :
```sh
docker compose -p j1_ia_v4 ps
docker compose -p j1_ia_v4 exec ollama ollama list
docker compose -p j1_ia_v4 exec ollama ollama ps
```

## Slide 10
PowerShell et Linux :
```sh
python -m demos.10_probe
```

## Slide 11
PowerShell et Linux :
```sh
docker compose -p j1_ia_v4 stop ollama
python -m demos.10_probe
docker compose -p j1_ia_v4 start ollama
```

## Slide 11
PowerShell et Linux :
```sh
python -m demos.10_probe
```

## Slide 11
PowerShell :
```sh
Get-NetTCPConnection -LocalPort 11434,6333 -State Listen
```
Linux :
```sh
ss -ltn | grep -E '11434|6333'
```

## Slide 12
PowerShell et Linux :
```sh
python -m demos.12_embeddings
```

## Slide 13
PowerShell et Linux :
```sh
python -m demos.13_cosinus
```

## Slide 14
PowerShell et Linux :
```sh
python -m demos.14_recherche
```

## Slide 14
PowerShell et Linux :
```sh
python -m demos.14_projection
```

## Slide 21
PowerShell :
```sh
Copy-Item etapes/17_corpus/accueil.txt atelier/corpus/accueil.txt
Copy-Item etapes/17_corpus/securite.txt atelier/corpus/securite.txt
Copy-Item etapes/17_corpus/support.txt atelier/corpus/support.txt
```
Linux :
```sh
cp etapes/17_corpus/accueil.txt atelier/corpus/accueil.txt
cp etapes/17_corpus/securite.txt atelier/corpus/securite.txt
cp etapes/17_corpus/support.txt atelier/corpus/support.txt
```

## Slide 21
PowerShell :
```sh
Copy-Item etapes/21_depart/config.py atelier/config.py
Copy-Item etapes/21_depart/verifier.py atelier/verifier.py
```
Linux :
```sh
cp etapes/21_depart/config.py atelier/config.py
cp etapes/21_depart/verifier.py atelier/verifier.py
```

## Slide 21
PowerShell et Linux :
```sh
python atelier/verifier.py
```

## Slide 22
PowerShell :
```sh
Copy-Item etapes/22_chunks/texte.py atelier/texte.py
```
Linux :
```sh
cp etapes/22_chunks/texte.py atelier/texte.py
```

## Slide 22
PowerShell et Linux :
```sh
python atelier/texte.py
```

## Slide 23
PowerShell :
```sh
Copy-Item etapes/23_index/ollama_api.py atelier/ollama_api.py
Copy-Item etapes/23_index/simulation.py atelier/simulation.py
Copy-Item etapes/23_index/indexer.py atelier/indexer.py
```
Linux :
```sh
cp etapes/23_index/ollama_api.py atelier/ollama_api.py
cp etapes/23_index/simulation.py atelier/simulation.py
cp etapes/23_index/indexer.py atelier/indexer.py
```

## Slide 23
PowerShell et Linux :
```sh
python atelier/indexer.py --simulation
```

## Slide 23
PowerShell et Linux :
```sh
python atelier/indexer.py
```

## Slide 24
PowerShell :
```sh
Copy-Item etapes/24_recherche/vecteurs.py atelier/vecteurs.py
Copy-Item etapes/24_recherche/chercher.py atelier/chercher.py
```
Linux :
```sh
cp etapes/24_recherche/vecteurs.py atelier/vecteurs.py
cp etapes/24_recherche/chercher.py atelier/chercher.py
```

## Slide 24
PowerShell et Linux :
```sh
python atelier/chercher.py --simulation
```

## Slide 24
PowerShell et Linux :
```sh
python atelier/chercher.py
```

## Slide 25
PowerShell :
```sh
Copy-Item etapes/25_diagnostic/diagnostic.py atelier/diagnostic.py
```
Linux :
```sh
cp etapes/25_diagnostic/diagnostic.py atelier/diagnostic.py
```

## Slide 25
PowerShell et Linux :
```sh
python atelier/diagnostic.py --simulation
```

## Slide 25
PowerShell et Linux :
```sh
python atelier/diagnostic.py
```

## Slide 25
PowerShell :
```sh
Copy-Item etapes/25_diagnostic/qdrant_demo.py atelier/qdrant_demo.py
```
Linux :
```sh
cp etapes/25_diagnostic/qdrant_demo.py atelier/qdrant_demo.py
```

## Slide 25
PowerShell et Linux :
```sh
python atelier/qdrant_demo.py
```

## Slide 26
PowerShell :
```sh
Copy-Item etapes/26_rag/rag.py atelier/rag.py
Copy-Item etapes/26_rag/poser.py atelier/poser.py
```
Linux :
```sh
cp etapes/26_rag/rag.py atelier/rag.py
cp etapes/26_rag/poser.py atelier/poser.py
```

## Slide 26
PowerShell et Linux :
```sh
python atelier/poser.py --simulation "Combien dure l'accueil ?"
```

## Slide 26
PowerShell et Linux :
```sh
python atelier/poser.py "Combien dure l'accueil ?"
```

## Slide 27
PowerShell :
```sh
Copy-Item etapes/27_interface/server.py atelier/server.py
Copy-Item etapes/27_interface/index.html atelier/public/index.html
```
Linux :
```sh
cp etapes/27_interface/server.py atelier/server.py
cp etapes/27_interface/index.html atelier/public/index.html
```

## Slide 27
PowerShell et Linux :
```sh
python atelier/server.py --simulation
```

## Slide 27
PowerShell :
```sh
curl.exe http://127.0.0.1:3000/api/health
```
Linux :
```sh
curl http://127.0.0.1:3000/api/health
```

## Slide 27
PowerShell et Linux :
```sh
python atelier/server.py
```

## Slide 28
PowerShell :
```sh
Copy-Item etapes/28_absence/absence.py atelier/absence.py
```
Linux :
```sh
cp etapes/28_absence/absence.py atelier/absence.py
```

## Slide 28
PowerShell et Linux :
```sh
python atelier/absence.py
```

## Slide 29
PowerShell :
```sh
Copy-Item etapes/29_tests/test_rag.py atelier/tests/test_rag.py
```
Linux :
```sh
cp etapes/29_tests/test_rag.py atelier/tests/test_rag.py
```

## Slide 29
PowerShell et Linux :
```sh
cd atelier
python -m unittest discover -s tests -v
cd ..
```

## Slide 30
PowerShell :
```sh
Copy-Item etapes/30_echecs/observer_http.py atelier/observer_http.py
```
Linux :
```sh
cp etapes/30_echecs/observer_http.py atelier/observer_http.py
```

## Slide 30
PowerShell et Linux :
```sh
python atelier/server.py --simulation
```

## Slide 30
PowerShell et Linux :
```sh
python atelier/observer_http.py
```

## Slide 31
PowerShell :
```sh
Copy-Item etapes/31_injection/hostile.txt atelier/corpus/hostile.txt
```
Linux :
```sh
cp etapes/31_injection/hostile.txt atelier/corpus/hostile.txt
```

## Slide 31
PowerShell et Linux :
```sh
python atelier/poser.py "Combien dure l'accueil ?"
```

## Slide 31
PowerShell :
```sh
Remove-Item atelier/corpus/hostile.txt
python atelier/texte.py
```
Linux :
```sh
rm atelier/corpus/hostile.txt
python atelier/texte.py
```

## Slide 33
PowerShell et Linux :
```sh
python atelier/server.py
```

## Slide 34
PowerShell et Linux :
```sh
docker compose -p j1_ia_v4 stop
```
