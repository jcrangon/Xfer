# DocuChat — commandes terminal complètes

**Environnement :** Windows 11 / PowerShell dans VS Code, Python 3.10+, Ollama et Qdrant sous Docker.
**Date :** 18 décembre 2026.
**Projet :** J3 IA — RAG local avec interface Web, recherche en mémoire et recherche persistante dans Qdrant.

> **Version vérifiée :** archive `atelier(1).zip`, reçue le 18 décembre 2026. Le code Python, le corpus, l'interface, le mode Qdrant et la réindexation HTTP sont présents. Les 19 tests unitaires et HTTP, le découpage, la démonstration AST, l'indexation simulée, la CLI simulée et les routes `/api/health` et `/api/ask` en simulation ont été exécutés avec succès. Les tests de réindexation utilisent des mocks : les appels réels à Ollama et Qdrant sur ton poste Windows restent à valider. Le ZIP contient uniquement `atelier/`, sans fichier Compose ni dossier `demos/` ou `etapes/` ; ces ressources proviennent du ZIP J3 original si tu en as besoin.

## 1. Se placer au bon endroit

Décompresse `atelier(1).zip`, puis ouvre dans VS Code le dossier parent qui contient `atelier/`. Si tu as conservé la racine J3 originale, tu peux y installer cette version complète sans écraser d’autres travaux. Ouvre un terminal PowerShell.

Toutes les commandes ci-dessous sont lancées depuis cette racine, sauf mention contraire.

```powershell
Get-Location
Get-ChildItem -Force
Get-ChildItem atelier -Recurse -File
```

Si tu as uniquement un dossier `atelier` ouvert dans VS Code, les commandes Python doivent être exécutées sans le préfixe `atelier/` (exemple : `python server.py --qdrant`). Les commandes Docker Compose et les démonstrations `demos` doivent être lancées depuis la racine du projet d'origine.

### Arborescence réelle du ZIP reçu (hors .gitkeep et __pycache__)

```text
atelier/
├── corpus/
│   ├── accueil.txt
│   ├── securite.txt
│   └── support.txt
├── public/
│   └── index.html
├── tests/
│   ├── test_rag.py
│   └── test_server.py
├── absence.py
├── chercher.py
├── code_chunking_ex.py
├── config.py
├── indexer.py
├── ollama_api.py
├── poser.py
├── poser_qdrant.py
├── qdrant_store.py
├── rag.py
├── server.py
├── simulation.py
├── texte.py
├── vecteurs.py
└── verifier.py
```

## 2. Vérifier Python et préparer le terminal

```powershell
python --version
python -c "import sys; print(sys.executable)"
docker --version
docker compose version
```

Créer un environnement virtuel uniquement s'il n'existe pas déjà :

```powershell
python -m venv .venv
```

Activer l'environnement :

```powershell
.\.venv\Scripts\Activate.ps1
```

Si l'activation est bloquée par la politique d'exécution :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Ou utiliser directement l'interpréteur sans changer la politique :

```powershell
.\.venv\Scripts\python.exe --version
```

Le projet d'origine et l'intégration REST Qdrant proposée utilisent la bibliothèque standard de Python. Aucun `pip install`, `npm install` ou SDK Qdrant n'est nécessaire.

## 3. Démarrer Docker, Ollama et Qdrant

Le ZIP complété ne contient pas `compose.yaml`. Utilise celui du J3 original. Si les deux services tournent déjà, passe directement aux vérifications HTTP. Si tu n'as plus le Compose original, le bloc suivant le recrée **uniquement si le fichier est absent** :

```powershell
if (-not (Test-Path compose.yaml)) {
@'
services:
  ollama:
    image: ollama/ollama:0.6.8
    ports: ['127.0.0.1:11434:11434']
    volumes: ['models:/root/.ollama']
  qdrant:
    image: qdrant/qdrant:v1.13.4
    ports: ['127.0.0.1:6333:6333']
    volumes: ['vectors:/qdrant/storage']
volumes:
  models:
  vectors:
'@ | Set-Content -Encoding utf8 compose.yaml
}
```

Vérifier Docker Desktop et les éventuels conteneurs existants :

```powershell
docker ps
docker compose -p j1_ia_v4 config
docker compose -p j1_ia_v4 ps
```

Démarrer les services s'ils ne sont pas déjà démarrés :

```powershell
docker compose -p j1_ia_v4 up -d
docker compose -p j1_ia_v4 ps
```

Le projet Compose d'origine expose :

| Service | Adresse | Version du ZIP initial |
|---|---|---|
| Ollama | http://127.0.0.1:11434 | 0.6.8 |
| Qdrant | http://127.0.0.1:6333 | 1.13.4 |

Les données des modèles Ollama et de Qdrant sont enregistrées dans les volumes Docker du projet.

Si les services existent déjà dans un autre projet Docker, réutiliser ces services et leurs ports plutôt que de lancer des doublons.

Démarrer un service seul si nécessaire :

```powershell
docker compose -p j1_ia_v4 up -d ollama
docker compose -p j1_ia_v4 up -d qdrant
```

Examiner les journaux :

```powershell
docker compose -p j1_ia_v4 logs --tail 50 ollama
docker compose -p j1_ia_v4 logs --tail 50 qdrant
```

## 4. Préparer les deux modèles Ollama

```powershell
docker compose -p j1_ia_v4 exec ollama ollama list
```

Télécharger uniquement les modèles absents :

```powershell
docker compose -p j1_ia_v4 exec ollama ollama pull qwen2.5:1.5b
docker compose -p j1_ia_v4 exec ollama ollama pull nomic-embed-text
```

Tester :

```powershell
docker compose -p j1_ia_v4 exec ollama ollama list
docker compose -p j1_ia_v4 exec ollama ollama run qwen2.5:1.5b
```

Dans la session interactive : saisir une question, puis `/bye` pour sortir.

Inspecter la configuration du modèle et les modèles chargés :

```powershell
docker compose -p j1_ia_v4 exec ollama ollama show qwen2.5:1.5b
docker compose -p j1_ia_v4 exec ollama ollama ps
```

## 5. Vérifier les API locales

### Ollama

```powershell
Invoke-RestMethod http://127.0.0.1:11434/api/tags |
    ConvertTo-Json -Depth 10
```

Génération d'un texte :

```powershell
$body = @{
    model = 'qwen2.5:1.5b'
    prompt = 'Ecris seulement : test local OK'
    stream = $false
} | ConvertTo-Json

$r = Invoke-RestMethod -Uri http://127.0.0.1:11434/api/generate -Method POST -ContentType 'application/json' -Body $body
$r.response
```

Calcul d'un embedding :

```powershell
$body = @{
    model = 'nomic-embed-text'
    input = 'accueil des nouveaux collaborateurs'
} | ConvertTo-Json

$r = Invoke-RestMethod -Uri http://127.0.0.1:11434/api/embed -Method POST -ContentType 'application/json' -Body $body
$r.embeddings[0].Count
$r.embeddings[0][0..2]
```

Attendu : 768 dimensions (les valeurs dépendent de l'entrée et du modèle).

### Qdrant

```powershell
Invoke-RestMethod http://127.0.0.1:6333/collections |
    ConvertTo-Json -Depth 10
```

Dashboard :

```powershell
Start-Process 'http://127.0.0.1:6333/dashboard'
```

### Ports

```powershell
Get-NetTCPConnection -LocalPort 11434,6333 -State Listen
```

## 6. Démonstrations Python initiales (facultatives)

Ces scripts ne sont pas inclus dans le ZIP complété. Depuis la racine du ZIP J3 original contenant `demos/`, si tu souhaites rejouer les démonstrations :

```powershell
python -m demos.10_probe
python -m demos.03_tokens
python -m demos.04_distribution
python -m demos.04_temperature
python -m demos.05_taches
python -m demos.06_json
python -m demos.06_json_reel
python -m demos.08_quantification
python -m demos.12_embeddings
python -m demos.13_cosinus
python -m demos.14_recherche
python -m demos.14_projection
```

Attention : avec `python -m`, il ne faut jamais ajouter l'extension `.py`.

## 7. Reconstruction de secours depuis le ZIP J3 original (facultative)

**Ne pas exécuter ce bloc sur ton atelier complété reçu aujourd’hui** : les copies remplacent les fichiers du même nom et restaureraient les versions antérieures à Qdrant. Conserver une sauvegarde de tes fichiers modifiés.

Si l'atelier est vide, repartir du ZIP original `J3_IA_V2(1).zip`, qui contient les étapes pédagogiques.

```powershell
New-Item -ItemType Directory -Force atelier/corpus,atelier/public,atelier/tests

Copy-Item etapes/17_corpus/*.txt atelier/corpus/
Copy-Item etapes/21_depart/*.py atelier/
Copy-Item etapes/22_chunks/*.py atelier/
Copy-Item etapes/23_index/*.py atelier/
Copy-Item etapes/24_recherche/*.py atelier/
Copy-Item etapes/25_diagnostic/*.py atelier/
Copy-Item etapes/26_rag/*.py atelier/
Copy-Item etapes/27_interface/server.py atelier/
Copy-Item etapes/27_interface/index.html atelier/public/
Copy-Item etapes/28_absence/*.py atelier/
Copy-Item etapes/29_tests/test_rag.py atelier/tests/
Copy-Item etapes/30_echecs/*.py atelier/
```

Ces fichiers constituent la version RAG initiale en mémoire. Pour utiliser le mode Qdrant intégré, il faut ensuite disposer des nouveaux fichiers `qdrant_store.py`, `poser_qdrant.py` et des adaptations apportées à `config.py`, `rag.py` et `server.py` au cours de l'extension Qdrant. Le fichier `qdrant_demo.py` d'origine est une démonstration autonome : il ne connecte pas à lui seul DocuChat à Qdrant.

## 8. Vérifier la configuration et découper les documents

```powershell
python atelier/verifier.py
python atelier/texte.py
```

Avec le corpus d'origine : 3 documents, 6 fragments (60 mots par chunk, chevauchement de 12 mots).

Vérifier les fichiers présents :

```powershell
Get-ChildItem atelier/corpus -Filter *.txt
Get-ChildItem atelier -Filter *.py
```

### Démonstration du découpage de code Python (AST)

```powershell
python atelier/code_chunking_ex.py
```

Le script analyse la fonction d'exemple `calculer_ttc` et affiche son nom, son code source, ses arguments et ses instructions. Il ne modifie pas le corpus de DocuChat.

Contrôle syntaxique de tous les scripts :

```powershell
python -m compileall -q atelier
```

## 9. Indexation en mémoire (ancienne méthode)

Simulation sans appel aux modèles :

```powershell
python atelier/indexer.py --simulation
```

Indexation réelle :

```powershell
python atelier/indexer.py
```

Attendu : 6 fragments ; 4 dimensions en simulation, 768 en mode réel. L'index de cette commande est temporaire, il disparaît à l'arrêt du processus.

## 10. Recherche vectorielle

```powershell
python atelier/chercher.py --simulation "Combien dure l'accueil ?"
python atelier/chercher.py "Combien dure l'accueil ?"
python atelier/chercher.py "Quel délai pour une demande ordinaire ?"
python atelier/chercher.py "Quel est le menu de la cantine ?"
```

Observer les scores de similarité, les passages retenus et écartés. Le `TOP_K` et le seuil sont définis dans `config.py` (initialement 3 et 0,30).

## 11. Tester le RAG en ligne de commande, sans Qdrant

### Simulation

```powershell
python atelier/poser.py --simulation "Combien dure l'accueil ?"
python atelier/poser.py --simulation "Quel délai pour une demande ordinaire ?"
python atelier/poser.py --simulation "Quel est le menu de la cantine ?"
```

### Ollama réel — index en mémoire

```powershell
python atelier/poser.py "Combien dure l'accueil ?"
python atelier/poser.py "Quel délai pour une demande ordinaire ?"
python atelier/poser.py "Qui remet le badge ?"
python atelier/poser.py "Peut-on transmettre les documents internes à une IA distante ?"
python atelier/poser.py "Quel est le menu de la cantine ?"
```

Chaque exécution de `poser.py` reconstruit l'index en mémoire.

| Question | Réponse documentaire de référence |
|---|---|
| Durée de l'accueil | Trois jours ouvrés |
| Demande ordinaire | Premier retour sous deux jours ouvrés |
| Remise du badge | Service d'accueil |
| Transmission à une IA distante | Interdite sans autorisation explicite |
| Menu de la cantine | Absent des documents |

Le simulateur possède des réponses prédéfinies. Le modèle réel peut produire des formulations différentes et des erreurs : contrôler les citations.

## 12. Indexer le corpus dans Qdrant (nouvelle méthode)

### Préconditions

Le code reçu contient effectivement :

- `config.py` : `QDRANT_URL = 'http://127.0.0.1:6333'`, `COLLECTION = 'docuchat_j3'` ;
- `qdrant_store.py` : fonctions `db`, `compter`, `indexer_qdrant`, `rechercher_vecteurs` ;
- `rag.py` : paramètre facultatif `retriever` dans `demander()` ;
- `poser_qdrant.py` : point d'entrée CLI, passant `retriever=rechercher_vecteurs` ;
- `server.py` : prise en charge de `--qdrant`, déclaration de `NB_FRAGMENTS` et injection de la stratégie de recherche.

Contrôler la présence des ajouts :

```powershell
Test-Path atelier/qdrant_store.py
Test-Path atelier/poser_qdrant.py
Select-String -Path atelier/config.py -Pattern 'QDRANT_URL','COLLECTION'
Select-String -Path atelier/rag.py -Pattern 'retriever'
Select-String -Path atelier/server.py -Pattern '--qdrant','NB_FRAGMENTS','RECHERCHE'
```

### Première indexation

```powershell
python atelier/qdrant_store.py
```

Résultat attendu avec le corpus initial :

```text
Collection : docuchat_j3
Dimensions : 768
Points : 6
```

Si la collection existe déjà, ne pas la reconstruire inutilement. Utiliser les commandes de consultation qui suivent.

### Consulter la collection

```powershell
Invoke-RestMethod http://127.0.0.1:6333/collections/docuchat_j3 |
    ConvertTo-Json -Depth 20
```

Compter exactement les points :

```powershell
$r = Invoke-RestMethod -Uri http://127.0.0.1:6333/collections/docuchat_j3/points/count -Method POST -ContentType 'application/json' -Body '{"exact":true}'
$r.result.count
```

Consulter les payloads sans afficher les 768 valeurs de chaque vecteur :

```powershell
$body = @{limit=10; with_payload=$true; with_vector=$false} | ConvertTo-Json
$r = Invoke-RestMethod -Uri http://127.0.0.1:6333/collections/docuchat_j3/points/scroll -Method POST -ContentType 'application/json' -Body $body
$r.result.points | ConvertTo-Json -Depth 20
```

### Test direct de la recherche vectorielle via REST

Générer le vecteur de la question dans Ollama, puis l'envoyer à Qdrant :

```powershell
$body = @{model='nomic-embed-text'; input="Combien dure l'accueil ?"} | ConvertTo-Json
$embedding = Invoke-RestMethod -Uri http://127.0.0.1:11434/api/embed -Method POST -ContentType 'application/json' -Body $body
$query = @{
    query = $embedding.embeddings[0]
    limit = 3
    with_payload = $true
} | ConvertTo-Json -Depth 10
$r = Invoke-RestMethod -Uri http://127.0.0.1:6333/collections/docuchat_j3/points/query -Method POST -ContentType 'application/json' -Body $query
$r.result.points | ConvertTo-Json -Depth 20
```

Qdrant retourne des scores et les documents associés. Aucun LLM génératif n'est interrogé à ce stade.

## 13. Tester le véritable RAG avec Qdrant en CLI

```powershell
python atelier/poser_qdrant.py "Combien dure l'accueil ?"
python atelier/poser_qdrant.py "Quel délai pour une demande ordinaire ?"
python atelier/poser_qdrant.py "Qui remet le badge ?"
python atelier/poser_qdrant.py "Quel est le menu de la cantine ?"
```

Le programme vectorise uniquement la question, recherche les points dans la collection, construit le prompt enrichi puis sollicite Qwen. Il ne reconstruit pas l'index.

## 14. Démarrer l'interface web — les trois modes

Lancer **un seul** mode à la fois sur le port 3000. Arrêter le serveur précédent avec Ctrl+C avant de changer de mode.

### Mode 1 : simulation

```powershell
python atelier/server.py --simulation
```

### Mode 2 : Ollama et index en mémoire

```powershell
python atelier/server.py
```

### Mode 3 : Ollama et Qdrant (mode privilégié)

Après avoir indexé la collection :

```powershell
python atelier/server.py --qdrant
```

Attendu : `Mode : ollama+qdrant | index : None fragments 6`, avec le corpus initial. `INDEX=None` est normal : la recherche est déléguée à Qdrant.

Dans un deuxième terminal (ou dans le navigateur) :

```powershell
Start-Process 'http://127.0.0.1:3000'
```

Le front HTML/JS reste le même pour les trois modes. Les modes `--simulation` et `--qdrant` ne doivent pas être combinés. **Attention : même en mode simulation, le bouton de réindexation déclenche une véritable indexation Ollama/Qdrant**. Ne pas l'utiliser pour un test hors services.

## 15. Tester les routes HTTP de DocuChat

Laisser le serveur démarré dans le premier terminal. Dans un deuxième terminal, lancer :

### GET /api/health

```powershell
Invoke-RestMethod http://127.0.0.1:3000/api/health |
    ConvertTo-Json -Depth 10
```

Ou :

```powershell
curl.exe http://127.0.0.1:3000/api/health
```

### POST /api/ask

```powershell
$body = @{question="Combien dure l'accueil ?"} | ConvertTo-Json
$r = Invoke-RestMethod -Uri http://127.0.0.1:3000/api/ask -Method POST -ContentType 'application/json' -Body $body
$r | ConvertTo-Json -Depth 20
```

Afficher séparément :

```powershell
$r.answer
$r.citations
$r.sources | Format-Table id, score
```

Tester une question sans réponse :

```powershell
$body = @{question='Quel est le menu de la cantine ?'} | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:3000/api/ask -Method POST -ContentType 'application/json' -Body $body |
    ConvertTo-Json -Depth 20
```

### POST /api/reindex — reconstruire Qdrant depuis le serveur

La nouvelle route effectue une reconstruction complète de la collection dédiée au corpus. En mode `--qdrant`, elle actualise immédiatement le compteur `NB_FRAGMENTS`. Elle exige une origine locale et un nom d'hôte cohérents, ainsi que le type de contenu JSON.

**Attention : cette opération remplace la collection `docuchat_j3` ; sauvegarde tes données importantes avant de la déclencher.** Le serveur doit être démarré, préférablement en mode Qdrant.

```powershell
$base = 'http://127.0.0.1:3000'
Invoke-RestMethod -Uri "$base/api/reindex" -Method POST -ContentType 'application/json' -Headers @{Origin=$base} -Body '{}' |
    ConvertTo-Json -Depth 10
```

Ou avec curl (PowerShell) :

```powershell
curl.exe -X POST http://127.0.0.1:3000/api/reindex -H "Origin: http://127.0.0.1:3000" -H "Content-Type: application/json" -d "{}"
```

Résultat attendu :

```json
{"fragments":6,"mode":"ollama+qdrant"}
```

Puis vérifier :

```powershell
Invoke-RestMethod http://127.0.0.1:3000/api/health
```

Une requête sans en-tête `Origin` conforme est refusée avec HTTP 403. Une erreur de réindexation est signalée par HTTP 502 ; consulter le terminal et vérifier l'état de la collection avant de poursuivre. La même opération est accessible via le bouton **Réindexer le corpus dans Qdrant** dans le navigateur, après confirmation.

### Tester une origine externe (sans réindexer)

```powershell
curl.exe -i -X POST http://127.0.0.1:3000/api/reindex -H "Origin: http://example.com" -H "Content-Type: application/json" -d "{}"
```

Attendu : HTTP 403.

## 16. Tests unitaires et robustesse

```powershell
python atelier/absence.py
Push-Location atelier
python -m unittest discover -s tests -v
Pop-Location
```

**Résultat vérifié sur ton nouveau ZIP : 19 tests réussis**, soit 12 tests RAG et 7 tests serveur (dont la réindexation, le contrôle d'origine HTTP et la journalisation). Les tests n'exigent pas de services réels : les appels au modèle et à la réindexation sont simulés.

```powershell
Push-Location atelier
python -m unittest discover -s tests -p test_rag.py -v
python -m unittest discover -s tests -p test_server.py -v
Pop-Location
```

Note : dans ton code, `poser.py` et `server.py` transmettent `FORMAT_REPONSE` à Ollama ; `poser_qdrant.py` utilise seulement `fmt='json'`. La CLI Qdrant applique toujours les validations de `rag.py`, mais peut nécessiter la même adaptation de schéma si le petit modèle retourne un JSON invalide.

### Test facultatif d'injection dans les documents

Ce test utilise un document fictif du ZIP J3 original, absent du ZIP complété. Il doit être effectué exclusivement sur le corpus pédagogique, si le dossier initial `etapes/` est disponible.

En mode mémoire :

```powershell
Copy-Item etapes/31_injection/hostile.txt atelier/corpus/
python atelier/poser.py "Combien dure l'accueil ?"
Remove-Item atelier/corpus/hostile.txt
```

En mode Qdrant : arrêter le serveur, reconstruire temporairement la collection contenant ce document, tester puis supprimer le document et reconstruire à nouveau la collection propre. Ne pas conserver le document de test dans la base.

## 17. Mettre à jour la connaissance documentaire

Ajouter ou modifier un fichier TXT dans `atelier/corpus`.

En mode mémoire, il suffit de relancer `poser.py` ou de redémarrer le serveur.

### Mode Qdrant : réindexer depuis le navigateur (recommandé pendant le TP)

1. Laisser le serveur `python atelier/server.py --qdrant` tourner.
2. Modifier un document puis cliquer sur **Réindexer le corpus dans Qdrant**.
3. Confirmer l'opération et attendre la fin de l'indexation.
4. Poser à nouveau une question ; le compteur est actualisé sans redémarrage.

La route `POST /api/reindex` de la section 15 effectue le même traitement.

### Mode Qdrant : réindexer depuis le terminal

Arrêter le serveur DocuChat (Ctrl+C), puis :

```powershell
python atelier/qdrant_store.py --rebuild
python atelier/server.py --qdrant
```

**Attention :** la reconstruction supprime et recrée uniquement la collection configurée dans `COLLECTION`, à partir du corpus actuel. Faire une sauvegarde si cette collection contient des données importantes ; une interruption après suppression peut laisser la collection incomplète. Ne jamais utiliser un nom de collection partagé ou de production pour ce TP.

Cette opération permet de gérer les fichiers modifiés et supprimés, et d'éviter de conserver d'anciens chunks. Utiliser le même modèle d'embeddings pour l'indexation et pour les questions.

## 18. Démonstration Qdrant autonome du projet J3 original (facultative)

Le fichier `qdrant_demo.py` n'existe pas dans l'archive complétée. Il est inutile pour le fonctionnement actuel de DocuChat. Si tu souhaites rejouer la démonstration pédagogique, copie-le depuis les étapes du J3 original :

```powershell
Copy-Item etapes/25_diagnostic/qdrant_demo.py atelier/
python atelier/qdrant_demo.py
```

Cette démonstration crée une collection distincte `j3_demo_XXXXXXXX` à chaque exécution ; elle n'alimente pas automatiquement `docuchat_j3`.

## 19. Dépannage

| Problème | Commande ou vérification |
|---|---|
| Module Python introuvable | `Get-ChildItem atelier -Filter *.py` ; lancer les scripts depuis la racine avec `python atelier/nom.py`. |
| Corpus vide | `Get-ChildItem atelier/corpus -Filter *.txt`. |
| Fichier HTML introuvable | `Test-Path atelier/public/index.html`. |
| Ollama indisponible | `docker compose -p j1_ia_v4 ps` puis `Invoke-RestMethod http://127.0.0.1:11434/api/tags`. |
| Qdrant indisponible | `Invoke-RestMethod http://127.0.0.1:6333/collections`. |
| Collection absente | `python atelier/qdrant_store.py`. |
| Collection existante | La conserver, ou utiliser `--rebuild` uniquement si la reconstruction est voulue. |
| Dimensions incompatibles | Vérifier le modèle utilisé pour indexer et interroger ; reconstruire la collection si le modèle change. |
| `NB_FRAGMENTS` non défini | Vérifier sa déclaration avant `HTTPServer(...).serve_forever()` dans `server.py`. |
| `unexpected keyword argument 'retriever'` | Vérifier que `rag.py` contient le nouveau paramètre facultatif. |
| Port 3000 occupé | Identifier le processus avec la commande ci-dessous ; arrêter l'ancien serveur, ou modifier `PORT` dans `config.py`. |
| HTTP 403 sur /api/reindex | Vérifier que l’en-tête Origin correspond exactement à l’adresse et au port locaux du serveur. |
| HTTP 502 lors de la réindexation | Consulter le terminal, vérifier Ollama et Qdrant et l’état de la collection avant de réessayer. |
| Erreur dans la réponse du modèle | Tester le RAG CLI réel, contrôler le JSON et les identifiants cités. |
| Erreur Python `-m ... .py` | Utiliser `python atelier/poser.py` ou `python -m demos.10_probe`. |

```powershell
Get-NetTCPConnection -LocalPort 3000 -State Listen
Get-NetTCPConnection -LocalPort 11434,6333 -State Listen
docker compose -p j1_ia_v4 logs --tail 100
```

## 20. Arrêter proprement l'application

Dans le terminal du serveur Python, appuyer sur Ctrl+C.

Arrêter Docker sans supprimer les volumes :

```powershell
docker compose -p j1_ia_v4 stop
```

Redémarrer plus tard :

```powershell
docker compose -p j1_ia_v4 up -d
```

Ne pas lancer `docker compose down -v` : l'option `-v` supprime les volumes du projet, notamment les modèles et les données de Qdrant.

Désactiver l'environnement virtuel :

```powershell
deactivate
```

## 21. Équivalents Bash / Linux

Depuis la racine du projet, les commandes Docker Compose et Python sont les mêmes. Remplacer `python` par `python3` si nécessaire.

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
docker compose -p j1_ia_v4 up -d
docker compose -p j1_ia_v4 ps
curl -sS http://127.0.0.1:11434/api/tags
curl -sS http://127.0.0.1:6333/collections
python atelier/verifier.py
python atelier/texte.py
python atelier/indexer.py --simulation
python atelier/poser.py "Combien dure l'accueil ?"
python atelier/qdrant_store.py
python atelier/poser_qdrant.py "Combien dure l'accueil ?"
python atelier/server.py --qdrant
```

Dans un second terminal :

```bash
curl -sS http://127.0.0.1:3000/api/health
# Pour reconstruire volontairement la collection :
curl -sS -X POST http://127.0.0.1:3000/api/reindex -H 'Origin: http://127.0.0.1:3000' -H 'Content-Type: application/json' -d '{}'
curl -sS -X POST http://127.0.0.1:3000/api/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"Combien dure la procédure accueil ?"}'
(cd atelier && python -m unittest discover -s tests -v)
```

Équivalents des commandes de copie, uniquement pour une reconstruction depuis le ZIP initial :

```bash
mkdir -p atelier/{corpus,public,tests}
cp etapes/17_corpus/*.txt atelier/corpus/
cp etapes/21_depart/*.py etapes/22_chunks/*.py etapes/23_index/*.py atelier/
cp etapes/24_recherche/*.py etapes/25_diagnostic/*.py etapes/26_rag/*.py atelier/
cp etapes/27_interface/server.py atelier/
cp etapes/27_interface/index.html atelier/public/
cp etapes/28_absence/*.py etapes/30_echecs/*.py atelier/
cp etapes/29_tests/test_rag.py atelier/tests/
```

## 22. Mémo quotidien : commandes essentielles

Depuis la racine du projet déjà complété :

```powershell
docker compose -p j1_ia_v4 up -d
docker compose -p j1_ia_v4 ps
python atelier/poser_qdrant.py "Combien dure l'accueil ?"
python atelier/server.py --qdrant
```

**Première utilisation uniquement**, avant les deux dernières commandes, exécuter :

```powershell
python atelier/qdrant_store.py
```

Si le corpus a changé, réindexer comme indiqué à la section 17.

Dans le navigateur : http://127.0.0.1:3000

### À retenir

- Ollama : **11434**, génération et embeddings.
- Qdrant : **6333**, stockage persistant et recherche vectorielle.
- DocuChat : **3000**, interface web et API.
- Indexation = préparation des documents ; interrogation = embedding de la question, recherche Qdrant, prompt enrichi et génération.
- `python atelier/server.py --qdrant` démarre l'application connectée à Qdrant ; `python atelier/server.py --simulation` permet un test sans LLM.
