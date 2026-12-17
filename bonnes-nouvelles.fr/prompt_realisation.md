# Prompt realisation du site (MVP)
Nous allons construire Bonnes Nouvelles.fr. Ne modifie pas encore de fichier. Explique
en cinq étapes comment obtenir un site simple avec HTML, CSS, JavaScript et JSON, sans
framework ni compte utilisateur. Chaque étape doit pouvoir être essayée avant la suivante. lis les fichiers .md presents dans le dossier bonnes-nouvelles.fr.

**réponse**
D’après les spécifications et l’architecture retenue :

1. Créer la page HTML : ajouter le titre, le bandeau « Nouvelles fictives à but pédagogique », un filtre et une zone de contenu. Essai : ouvrir la page et vérifier que ces éléments apparaissent.

2. Ajouter le CSS : présenter les futures nouvelles en cartes, côte à côte sur ordinateur et empilées sur téléphone. Essai : utiliser quelques cartes provisoires et redimensionner la fenêtre.

3. Charger les données JSON : remplacer les cartes provisoires par trois nouvelles fictives complètes, affichées par js/app.mjs et js/view.mjs. Essai : lancer un serveur local, par exemple python -m http.server depuis le dossier du site, puis ouvrir http://localhost:8000 et vérifier les trois cartes et leurs liens.

4. Valider et filtrer : placer ces règles dans js/domain.mjs. Refuser les données si une fiche n’a pas d’URL ; afficher « Aucune nouvelle disponible » pour une liste vide. Essai : sélectionner Solidarité puis Toutes, vider temporairement la liste et retirer une URL ; vérifier aussi que le bandeau reste visible.

5. Ajouter les tests : couvrir validation, filtre, affichage et erreurs dans tests/, sans dépendance, avec le module de test de Node.js. Essai : lancer node --test et vérifier que les tests réussissent.

**suite conversation: Prompt obtention squelette HTML**

Ex.1
Crées moi la structure de la page html proposée. Détaille chaque section, son emplacement dans la page, son objectif. respectes l'arborescence decrite dans le fichier cahier_mission_et specification_mvp. Ne creer rien d'autre que le html du site

Ex.2
Génère uniquement index.html pour Bonnes Nouvelles. Prépare le titre, le bandeau fictif, le sélecteur categorie avec les quatre valeurs toutes, science, solidarite, environnement, un paragraphe statut, un paragraphe erreur et une section nouvelles. Charge ./styles.css et
./app.mjs avec type module. Pas de bibliothèque. Ne crée aucune carte pour l’instant.

```Html
<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Bonnes Nouvelles.fr</title>
  <link rel="stylesheet" href="./styles.css">
</head>

<body>
  <header>
    <h1>Bonnes Nouvelles.fr</h1>
    <p>Nouvelles fictives à but pédagogique</p>
  </header>

  <main>
    <div>
      <label for="categorie">Catégorie</label>
      <select id="categorie" name="categorie">
        <option value="toutes">Toutes</option>
        <option value="science">Science</option>
        <option value="solidarite">Solidarité</option>
        <option value="environnement">Environnement</option>
      </select>
    </div>

    <p id="statut" role="status"></p>
    <p id="erreur" role="alert"></p>

    <section id="nouvelles" aria-labelledby="titre-nouvelles">
      <h2 id="titre-nouvelles">Les nouvelles</h2>
      <div id="cartes"></div>
    </section>
  </main>
  <script type="module" src="./js/app.mjs"></script>
</body>
</html>

```

**suite conversation: Prompt obtention css**
ecrit uniquement style.css pour notre page. Garde les classes conteneur, entete, bandeau, outils, grille, carte, categorie, meta vide, les id existants. utilise une largeur maximimale et 1470px pour la zone de contenu. utilise une grille CSS adaptée au mobile. utilises charte-graphique.md, et un contour visible au clavier.

```Css
:root {
  --color-primary: #2B1A12;
  --color-secondary: #4A2C1D;
  --color-background: #C6A786;
  --color-surface: #E5CDB2;
  --color-accent: #DDBA91;
  --color-border: #89694D;
  --color-text: #362319;
  --color-heading: #2B1A12;
  --color-text-inverse: #FFF2DF;
  --color-error: #7E2722;
  --color-focus: #7C3E14;
  --font-heading: Georgia, serif;
  --font-body: Arial, sans-serif;
  --container-max-width: 1470px;
  --shadow-card: 0 4px 12px rgba(43, 26, 18, 0.12);
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: var(--color-background);
  color: var(--color-text);
  font: 16px/1.6 var(--font-body);
}

h1,
h2,
h3 {
  margin-top: 0;
  color: var(--color-heading);
  font-family: var(--font-heading);
  line-height: 1.25;
}

h1 {
  font-size: 32px;
}

h2 {
  font-size: 26px;
}

h3 {
  font-size: 20px;
}

.conteneur,
main {
  width: min(100% - 32px, var(--container-max-width));
  margin-inline: auto;
}

header,
.entete {
  padding: 24px max(16px, calc((100% - var(--container-max-width)) / 2));
  background: var(--color-primary);
  color: var(--color-text-inverse);
}

header h1,
.entete h1 {
  margin-bottom: 24px;
  color: inherit;
  font-size: 32px;
}

header > p,
.bandeau {
  margin: 0;
  padding: 16px;
  border-radius: 8px;
  background: var(--color-accent);
  color: var(--color-text);
}

main {
  padding-block: 32px 48px;
}

.outils,
main > div:first-child {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 16px;
  margin-bottom: 24px;
}

label {
  font-weight: 600;
}

select,
button {
  min-height: 44px;
  padding: 8px 16px;
  border: 1px solid var(--color-secondary);
  border-radius: 8px;
  font: 600 14px var(--font-body);
}

select {
  max-width: 100%;
  background: var(--color-surface);
  color: var(--color-text);
}

select:hover {
  background: var(--color-accent);
}

button {
  background: var(--color-secondary);
  color: var(--color-text-inverse);
  cursor: pointer;
}

button:hover {
  background: var(--color-primary);
}

a {
  color: var(--color-secondary);
  text-decoration: underline;
  overflow-wrap: anywhere;
}

:focus-visible {
  outline: 3px solid var(--color-focus);
  outline-offset: 3px;
}

button:focus-visible,
header a:focus-visible,
.entete a:focus-visible {
  outline-color: var(--color-text-inverse);
}

#statut:not(:empty),
.vide {
  padding: 16px;
  border-radius: 8px;
  background: var(--color-accent);
  color: var(--color-text);
}

#erreur:not(:empty) {
  padding: 16px;
  border-radius: 8px;
  background: var(--color-surface);
  color: var(--color-error);
}

#statut:empty,
#erreur:empty {
  display: none;
}

.grille,
#cartes {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 24px;
}

.carte {
  min-width: 0;
  padding: 16px;
  border: 1px solid var(--color-border);
  border-radius: 12px;
  background: var(--color-surface);
  box-shadow: var(--shadow-card);
  overflow-wrap: anywhere;
}

.categorie {
  display: inline-block;
  padding: 4px 8px;
  border-radius: 999px;
  background: var(--color-accent);
  color: var(--color-secondary);
}

.meta {
  font-size: 13px;
}

@media (min-width: 768px) {
  .conteneur,
  main {
    width: min(100% - 64px, var(--container-max-width));
  }

  header,
  .entete {
    padding-inline: max(32px, calc((100% - var(--container-max-width)) / 2));
  }

  header h1,
  .entete h1 {
    font-size: 40px;
  }

  .grille,
  #cartes {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .carte {
    padding: 24px;
  }
}

@media (min-width: 1024px) {
  .grille,
  #cartes {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

@media (max-width: 767px) {
  select {
    width: 100%;
  }
}

```

**suite conversation:**
Ecris domain.mjs avec les CATEGORIES et la fonction filtrerNouvelle en te basant sur exemple.mjs

```Javascript
export const CATEGORIES = ['science', 'solidarite', 'environnement'];

export function filtrerNouvelle(items, categorie) {
  if (categorie === 'toutes') return [...items];

  return items.filter((item) => item.categorie === categorie);
}

```

**suite conversation:**
Ecris data/demo.json contenant  le json necessaire pour afficher 3 cartes dans notre page. Ne modifie aucun autre fichier et n'oublie aucune proproiété pour chaque nouvelle. Les id doivent etre uniques et numériques

```Json
[
  {
    "id": 1,
    "titre": "Un laboratoire imaginaire ouvre ses portes aux élèves",
    "resume": "Dans cet exemple fictif, une équipe présente des expériences scientifiques aux enfants.",
    "datePublication": "2026-10-20",
    "categorie": "science",
    "source": "Journal scientifique fictif",
    "url": "https://example.invalid/science"
  },
  {
    "id": 2,
    "titre": "Des bénévoles imaginaires réparent des vélos",
    "resume": "Dans ce scénario fictif, des bénévoles remettent des vélos en état pour une école.",
    "datePublication": "2026-10-21",
    "categorie": "solidarite",
    "source": "Bulletin solidaire fictif",
    "url": "https://example.invalid/solidarite"
  },
  {
    "id": 3,
    "titre": "Un quartier imaginaire crée un jardin partagé",
    "resume": "Dans cette histoire fictive, des habitants aménagent ensemble un espace vert.",
    "datePublication": "2026-10-22",
    "categorie": "environnement",
    "source": "Gazette environnementale fictive",
    "url": "https://example.invalid/environnement"
  }
]

```

**suite conversation:**
complete uniquement domain.mjs et ajoute une nouvelle fonction nommée validerActualite: objet, sept champs de texte non vides, categorie connue, datee AAAA-mm-jj existante, url https ou lien local ./source.html#xxx, longueur titre 160 et resumé 800 au maximum. Ajoute fonction validerLot: mode demo ou reel, items tableau, identifiant numerique uniqu. lève une erreur claire si probleme. n'invente aucune fiche.

```Javascript
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { validerActualite, validerLot } from '../js/domain.mjs';

const items = JSON.parse(readFileSync(new URL('../data/demo.json', import.meta.url), 'utf8'));
const actualite = items[0];

test('accepte les actualités de démonstration et un lot vide', () => {
  assert.equal(validerLot({ mode: 'demo', items }).items.length, 3);
  assert.deepEqual(validerLot({ mode: 'reel', items: [] }), { mode: 'reel', items: [] });
});

test('refuse une actualité invalide ou un champ textuel vide', () => {
  for (const valeur of [null, [], 'texte']) {
    assert.throws(() => validerActualite(valeur), /objet attendu/);
  }
  for (const champ of ['titre', 'resume', 'datePublication', 'categorie', 'source', 'url']) {
    assert.throws(() => validerActualite({ ...actualite, [champ]: ' ' }), new RegExp(champ));
  }
  assert.throws(() => validerActualite({ ...actualite, categorie: 'autre' }), /catégorie inconnue/);
});

test('contrôle le format et la validité de la date', () => {
  assert.doesNotThrow(() => validerActualite({ ...actualite, datePublication: '2024-02-29' }));
  for (const datePublication of ['2025-02-29', '2026-02-31', '2026-2-01']) {
    assert.throws(() => validerActualite({ ...actualite, datePublication }), /date/);
  }
});

test('accepte HTTPS et les liens locaux numériques, refuse les autres liens', () => {
  for (const url of ['https://example.invalid/article', './source.html#1', './source.html#123']) {
    assert.doesNotThrow(() => validerActualite({ ...actualite, url }));
  }
  for (const url of ['http://example.invalid', 'javascript:alert(1)', 'https://', './source.html#abc']) {
    assert.throws(() => validerActualite({ ...actualite, url }), /URL/);
  }
});

test('applique les limites de longueur du titre et du résumé', () => {
  assert.doesNotThrow(() => validerActualite({
    ...actualite, titre: 'a'.repeat(160), resume: 'a'.repeat(800),
  }));
  assert.throws(() => validerActualite({ ...actualite, titre: 'a'.repeat(161) }), /titre/);
  assert.throws(() => validerActualite({ ...actualite, resume: 'a'.repeat(801) }), /résumé/);
});

test('refuse un lot mal formé ou des identifiants invalides ou dupliqués', () => {
  assert.throws(() => validerLot(items), /objet attendu/);
  assert.throws(() => validerLot({ mode: 'autre', items }), /mode/);
  assert.throws(() => validerLot({ mode: 'demo', items: null }), /tableau/);
  for (const id of ['1', null, NaN, Infinity]) {
    assert.throws(() => validerLot({ mode: 'demo', items: [{ ...actualite, id }] }), /identifiant/);
  }
  assert.throws(() => validerLot({ mode: 'demo', items: [actualite, actualite] }), /dupliqué/);
});
```

**suite conversation:**
cree un fichier verfier.mjs permettant de verfier le bon fonctionnement des fonctions que tu viens d'ajouter ddans fomain.mjs.

```Javascript
import { readFile } from 'node:fs/promises';
import { validerLot, validerActualite } from './domain.mjs';
const fichier = new URL('../data/demo.json', import.meta.url);

const lot = JSON.parse(await readFile(fichier, 'utf8'));

console.log('Lot accepté :', validerLot({ mode: 'demo', items: lot }).items.length);
const fiche = { ...lot[0], url: '' };

try {
 validerActualite(fiche);
} catch (erreur) {
 console.log('Fiche refusée :', erreur.message);
}
```

**suite conversation:**
Écris app.mjs seulement. Importe les fonctionnes necessaires depuis domain.js. Crée afficher() qui efface les cartes, filtre les fiches, crée les cartes avec createElement et textContent, affiche le nombre de nouvelles et l’état vide et gere les interactions de l'utilisateur avec la liste derouolante contenant les filtres. Crée charger() qui utilise fetch, vérifie le statut, lit le JSON, valide puis affiche ou montre une erreur. Désactive le filtre pendant le chargement ou en cas d’erreur. Conserve les liens relatifs. Ajoute des cas de démonstration vide, invalide, absent, injection via une liste d’adresses locales fixes

```Javascript
import { filtrerNouvelle, validerLot } from './domain.mjs';

const cartes = document.querySelector('#cartes');
const filtre = document.querySelector('#categorie');
const statut = document.querySelector('#statut');
const erreur = document.querySelector('#erreur');

const chemins = new Map([
  ['demo', './data/demo.json'],
  ['vide', './data/vide.json'],
  ['invalide', './data/invalide.json'],
  ['absent', './data/absent.json'],
  ['injection', './data/injection.json'],
]);

let nouvelles = [];

function ajouterTexte(parent, balise, texte, classe) {
  const element = document.createElement(balise);
  element.textContent = texte;
  if (classe) element.className = classe;
  parent.append(element);
  return element;
}

function afficher() {
  cartes.replaceChildren();
  const visibles = filtrerNouvelle(nouvelles, filtre.value);

  if (visibles.length === 0) {
    statut.textContent = 'Aucune nouvelle disponible';
    return;
  }

  for (const item of visibles) {
    const carte = document.createElement('article');
    carte.className = 'carte';
    ajouterTexte(carte, 'p', item.categorie, 'categorie');
    ajouterTexte(carte, 'h3', item.titre);
    ajouterTexte(carte, 'p', item.resume);
    ajouterTexte(carte, 'p', `${item.datePublication} · ${item.source}`, 'meta');
    const lien = ajouterTexte(carte, 'a', 'Consulter la source');
    lien.setAttribute('href', item.url);
    cartes.append(carte);
  }

  statut.textContent = `${visibles.length} nouvelle${visibles.length > 1 ? 's' : ''} affichée${visibles.length > 1 ? 's' : ''}`;
}

async function charger() {
  filtre.disabled = true;
  cartes.replaceChildren();
  erreur.textContent = '';
  statut.textContent = 'Chargement…';

  try {
    const cas = new URLSearchParams(location.search).get('cas') ?? 'demo';
    const chemin = chemins.get(cas);
    if (!chemin) throw new Error('Cas de démonstration inconnu');

    const reponse = await fetch(chemin, { cache: 'no-store' });
    if (!reponse.ok) throw new Error(`Chargement impossible (HTTP ${reponse.status})`);
    const donnees = await reponse.json();
    const lot = Array.isArray(donnees) ? { mode: 'demo', items: donnees } : donnees;
    nouvelles = validerLot(lot).items;
    afficher();
    filtre.disabled = false;
  } catch (cause) {
    nouvelles = [];
    cartes.replaceChildren();
    statut.textContent = '';
    erreur.textContent = `Erreur de données : ${cause instanceof Error ? cause.message : String(cause)}`;
  }
}

filtre.addEventListener('change', afficher);
charger();

```

Creer server.mjs qui sert le json de demo.json sur la route /api/nouvelles surle port 3030.

**suite conversation:**
adapte app.js pour qu'il aille chercher le json sur le server codé dans server.mjs. Ne modifies pas server.mjs.

```Javascript
const chemins = new Map([
  ['demo', 'http://127.0.0.1:3030/api/nouvelles'],
  ['vide', './data/vide.json'],
  ['invalide', './data/invalide.json'],
  ['absent', './data/absent.json'],
  ['injection', './data/injection.json'],
]);
```

 -> Problemes de Cors

**suite conversation:**
je ne veux pas de proxy. acceptes les connexions depuis le server (ajoute les headers necessaires)

```Javascript
const serveur = createServer(async (req, res) => {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Access-Control-Allow-Origin', '*');
```

**suite conversation:**
Complete uniquement tests/domain.mjs sans modifier domain.mjs. Conserve les tests existants. Ajoute des essais pour laliste vide, url vide, 31 fevrier, categorie inconnue, identifiant dupliqué etc... et tous les tests aux limites necessaires pour correctement assurer les fonctions de domain.mjs. Ne pretend pas vérifier le navigateur. 

```Javascript
export const CATEGORIES = ['science', 'solidarite', 'environnement'];

export function filtrerNouvelle(items, categorie) {
  if (categorie === 'toutes') return [...items];

  return items.filter((item) => item.categorie === categorie);
}

export function validerActualite(item) {
  if (item === null || typeof item !== 'object' || Array.isArray(item)) {
    throw new Error('Actualité : objet attendu');
  }

  for (const champ of ['titre', 'resume', 'datePublication', 'categorie', 'source', 'url']) {
    if (typeof item[champ] !== 'string' || item[champ].trim() === '') {
      throw new Error(`Actualité : champ ${champ} non vide attendu`);
    }
  }

  if (!CATEGORIES.includes(item.categorie)) {
    throw new Error('Actualité : catégorie inconnue');
  }

  if (!/^\d{4}-\d{2}-\d{2}$/.test(item.datePublication)) {
    throw new Error('Actualité : date au format AAAA-MM-JJ attendue');
  }
  const date = new Date(`${item.datePublication}T00:00:00Z`);
  if (Number.isNaN(date.valueOf()) || date.toISOString().slice(0, 10) !== item.datePublication) {
    throw new Error('Actualité : date inexistante');
  }

  const lienLocal = /^\.\/source\.html#\d+$/.test(item.url);
  let lienHttps = false;
  if (/^https:\/\//i.test(item.url) && !/\s/.test(item.url)) {
    try {
      lienHttps = new URL(item.url).protocol === 'https:';
    } catch (erreur) {
      if (!(erreur instanceof TypeError)) throw erreur;
    }
  }
  if (!lienLocal && !lienHttps) {
    throw new Error('Actualité : URL HTTPS ou lien local de démonstration attendu');
  }

  if (item.titre.length > 160) {
    throw new Error('Actualité : titre limité à 160 caractères');
  }
  if (item.resume.length > 800) {
    throw new Error('Actualité : résumé limité à 800 caractères');
  }

  return { ...item };
}

export function validerLot(lot) {
  if (lot === null || typeof lot !== 'object' || Array.isArray(lot)) {
    throw new Error('Lot : objet attendu');
  }
  if (lot.mode !== 'demo' && lot.mode !== 'reel') {
    throw new Error('Lot : mode demo ou reel attendu');
  }
  if (!Array.isArray(lot.items)) {
    throw new Error('Lot : items doit être un tableau');
  }

  const identifiants = new Set();
  const items = lot.items.map((item) => {
    const actualite = validerActualite(item);
    if (typeof actualite.id !== 'number' || !Number.isFinite(actualite.id)) {
      throw new Error('Lot : identifiant numérique fini attendu');
    }
    if (identifiants.has(actualite.id)) {
      throw new Error(`Lot : identifiant ${actualite.id} dupliqué`);
    }
    identifiants.add(actualite.id);
    return actualite;
  });

  return { mode: lot.mode, items };
}
```









