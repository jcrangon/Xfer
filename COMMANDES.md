# J2 — commandes chronologiques

Le PDF contient les explications, les listings et les procédures. Ce fichier est uniquement un aide-mémoire.

## Slide 00 — Terminal — dossier contenant le ZIP
PowerShell
```powershell
Expand-Archive -LiteralPath .\J2_IA_V7.zip -DestinationPath .\J2_extrait
cd .\J2_extrait\J2_IA_V7
```
Linux
```bash
unzip J2_IA_V7.zip -d J2_extrait
cd J2_extrait/J2_IA_V7
```

## Slide 00 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
python --version
node --version
git --version
```
Linux
```bash
python3 --version
node --version
git --version
```

## Slide 05 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node 05_prompt/exemple.mjs
```
Linux
```bash
node 05_prompt/exemple.mjs
```

## Slide 06 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node 06_diff/avant.mjs
```
Linux
```bash
node 06_diff/avant.mjs
```

## Slide 06 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node 06_diff/apres.mjs
```
Linux
```bash
node 06_diff/apres.mjs
```

## Slide 06 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
git --no-pager diff --no-index -- 06_diff/avant.mjs 06_diff/apres.mjs
```
Linux
```bash
git --no-pager diff --no-index -- 06_diff/avant.mjs 06_diff/apres.mjs
```

## Slide 07 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node 07_api/server.mjs
```
Linux
```bash
node 07_api/server.mjs
```

## Slide 07 — Terminal 2 — racine J2_IA_V7
PowerShell
```powershell
python 07_api/observer.py http://127.0.0.1:3030/api/nouvelles http://127.0.0.1:3030/api/inconnue
```
Linux
```bash
python3 07_api/observer.py http://127.0.0.1:3030/api/nouvelles http://127.0.0.1:3030/api/inconnue
```

## Slide 08 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
python 08_json/comprendre.py
```
Linux
```bash
python3 08_json/comprendre.py
```

## Slide 09 — Terminal de démonstration neuf — racine J2_IA_V7
PowerShell
```powershell
Remove-Item Env:PROVIDER_API_KEY -ErrorAction SilentlyContinue
python 09_secrets/lire.py
```
Linux
```bash
unset PROVIDER_API_KEY
python3 09_secrets/lire.py
```

## Slide 09 — Même terminal de démonstration
PowerShell
```powershell
$env:PROVIDER_API_KEY = "EXEMPLE_FICTIF"
python 09_secrets/lire.py
Remove-Item Env:PROVIDER_API_KEY
```
Linux
```bash
export PROVIDER_API_KEY="EXEMPLE_FICTIF"
python3 09_secrets/lire.py
unset PROVIDER_API_KEY
```

## Slide 12 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
New-Item -ItemType Directory -Force atelier/public/data, atelier/tests | Out-Null
```
Linux
```bash
mkdir -p atelier/public/data atelier/tests
```

## Slide 14 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '14_html/public/index.html' 'atelier/public/index.html'
```
Linux
```bash
cp '14_html/public/index.html' 'atelier/public/index.html'
```

## Slide 14 — Terminal 2 — racine J2_IA_V7
PowerShell
```powershell
python -m http.server 8081 --bind 127.0.0.1 --directory atelier/public
```
Linux
```bash
python3 -m http.server 8081 --bind 127.0.0.1 --directory atelier/public
```

## Slide 15 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '15_css/public/styles.css' 'atelier/public/styles.css'
```
Linux
```bash
cp '15_css/public/styles.css' 'atelier/public/styles.css'
```

## Slide 16 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node atelier/demo-filtre.mjs
```
Linux
```bash
node atelier/demo-filtre.mjs
```

## Slide 17 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '17_donnees/public/data/demo.json' 'atelier/public/data/demo.json'
```
Linux
```bash
cp '17_donnees/public/data/demo.json' 'atelier/public/data/demo.json'
```

## Slide 17 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
python atelier/lire_json.py
```
Linux
```bash
python3 atelier/lire_json.py
```

## Slide 18 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '18_validation/public/domain.mjs' 'atelier/public/domain.mjs'
```
Linux
```bash
cp '18_validation/public/domain.mjs' 'atelier/public/domain.mjs'
```

## Slide 18 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node atelier/verifier.mjs
```
Linux
```bash
node atelier/verifier.mjs
```

## Slide 19 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '19_rendu/public/app.mjs' 'atelier/public/app.mjs'
```
Linux
```bash
cp '19_rendu/public/app.mjs' 'atelier/public/app.mjs'
```

## Slide 19 — Terminal 2 — uniquement si arrêté
PowerShell
```powershell
python -m http.server 8081 --bind 127.0.0.1 --directory atelier/public
```
Linux
```bash
python3 -m http.server 8081 --bind 127.0.0.1 --directory atelier/public
```

## Slide 20 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
New-Item -ItemType Directory -Force atelier/demo_api | Out-Null
```
Linux
```bash
mkdir -p atelier/demo_api
```

## Slide 20 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '20_api/demo_api/server.mjs' 'atelier/demo_api/server.mjs'
```
Linux
```bash
cp '20_api/demo_api/server.mjs' 'atelier/demo_api/server.mjs'
```

## Slide 20 — Terminal 3 — racine J2_IA_V7
PowerShell
```powershell
node atelier/demo_api/server.mjs
```
Linux
```bash
node atelier/demo_api/server.mjs
```

## Slide 20 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
python atelier/demo_api/compter.py
```
Linux
```bash
python3 atelier/demo_api/compter.py
```

## Slide 21 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node --test atelier/tests/domain.test.mjs
```
Linux
```bash
node --test atelier/tests/domain.test.mjs
```

## Slide 21 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '21_tests/tests/domain.test.mjs' 'atelier/tests/domain.test.mjs'
```
Linux
```bash
cp '21_tests/tests/domain.test.mjs' 'atelier/tests/domain.test.mjs'
```

## Slide 21 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node --test atelier/tests/domain.test.mjs
```
Linux
```bash
node --test atelier/tests/domain.test.mjs
```

## Slide 22 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node atelier/date.mjs
```
Linux
```bash
node atelier/date.mjs
```

## Slide 22 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '22_bug_date/public/domain.mjs' 'atelier/public/domain.mjs'
```
Linux
```bash
cp '22_bug_date/public/domain.mjs' 'atelier/public/domain.mjs'
```

## Slide 22 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node --test atelier/tests/domain.test.mjs
```
Linux
```bash
node --test atelier/tests/domain.test.mjs
```

## Slide 22 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '24_final/public/domain.mjs' 'atelier/public/domain.mjs'
```
Linux
```bash
cp '24_final/public/domain.mjs' 'atelier/public/domain.mjs'
```

## Slide 22 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node --test atelier/tests/domain.test.mjs
```
Linux
```bash
node --test atelier/tests/domain.test.mjs
```

## Slide 24 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
node --test atelier/tests/domain.test.mjs
```
Linux
```bash
node --test atelier/tests/domain.test.mjs
```

## Slide 24 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Recurse -Force 24_final/public/* atelier/public/
```
Linux
```bash
cp -a 24_final/public/. atelier/public/
```

## Slide 25 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
New-Item -ItemType Directory -Force publication/data | Out-Null
Copy-Item atelier/public/index.html, atelier/public/styles.css, atelier/public/app.mjs, atelier/public/domain.mjs, atelier/public/sources.html publication/
Copy-Item atelier/public/data/demo.json publication/data/
```
Linux
```bash
mkdir -p publication/data
cp atelier/public/index.html atelier/public/styles.css atelier/public/app.mjs atelier/public/domain.mjs atelier/public/sources.html publication/
cp atelier/public/data/demo.json publication/data/
```

## Slide 25 — Terminal 1 — racine J2_IA_V7
PowerShell
```powershell
Copy-Item -Force '25_publication/public/app.mjs' 'publication/app.mjs'
```
Linux
```bash
cp '25_publication/public/app.mjs' 'publication/app.mjs'
```

## Slide 25 — Terminal 2 — racine J2_IA_V7
PowerShell
```powershell
python -m http.server 8081 --bind 127.0.0.1 --directory publication
```
Linux
```bash
python3 -m http.server 8081 --bind 127.0.0.1 --directory publication
```

## Slide 26 — Terminal 1 — racine puis publication
PowerShell
```powershell
cd publication
git init -b main
git status
```
Linux
```bash
cd publication
git init -b main
git status
```

## Slide 26 — Terminal 1 — publication
PowerShell
```powershell
git config user.name "VOTRE NOM AUTORISE"
git config user.email "VOTRE ADRESSE AUTORISEE"
```
Linux
```bash
git config user.name "VOTRE NOM AUTORISE"
git config user.email "VOTRE ADRESSE AUTORISEE"
```

## Slide 26 — Terminal 1 — publication
PowerShell
```powershell
git add .
git status --short
git diff --cached --stat
git diff --cached
```
Linux
```bash
git add .
git status --short
git diff --cached --stat
git diff --cached
```

## Slide 26 — Terminal 1 — publication
PowerShell
```powershell
git commit -m "Premiere version Bonnes Nouvelles"
git status --short
git log -1 --oneline
```
Linux
```bash
git commit -m "Premiere version Bonnes Nouvelles"
git status --short
git log -1 --oneline
```

## Slide 27 — Terminal 1 — publication
PowerShell
```powershell
git remote add origin URL_REELLE_DU_DEPOT
git remote -v
git push -u origin main
```
Linux
```bash
git remote add origin URL_REELLE_DU_DEPOT
git remote -v
git push -u origin main
```

## Slide 31 — Terminal 4 — racine J2_IA_V7
PowerShell
```powershell
python -m http.server 8082 --bind 127.0.0.1 --directory atelier/public
```
Linux
```bash
python3 -m http.server 8082 --bind 127.0.0.1 --directory atelier/public
```

## Slide 31 — Terminal 1 — publication
PowerShell
```powershell
node --test ../atelier/tests/domain.test.mjs
```
Linux
```bash
node --test ../atelier/tests/domain.test.mjs
```

## Slide 32 — Terminal 1 — publication
PowerShell
```powershell
cd ..
```
Linux
```bash
cd ..
```