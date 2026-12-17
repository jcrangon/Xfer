# Prompt de code et de test

Écris un fichier exemple.mjs autonome, sans dépendance, contenant une fonction filtrer(items,
categorie). items est un tableau d’objets possédant une propriété categorie. Si categorie vaut
toutes, retourne une copie du tableau ; sinon retourne les objets de la catégorie choisie. Utilise
deux exemples, science et solidarite, puis affiche le nombre de résultats pour science, toutes et
environnement. Ne modifie aucun autre fichier.

```javascript
function filtrer(items, categorie) {
  if (categorie === 'toutes') return [...items];

  return items.filter((item) => item.categorie === categorie);
}

const items = [
  { categorie: 'science' },
  { categorie: 'solidarite' },
];

console.log('science :', filtrer(items, 'science').length);
console.log('toutes :', filtrer(items, 'toutes').length);
console.log('environnement :', filtrer(items, 'environnement').length);

```
**Important:**
Retenez que proceder avec des exemples unitaires fournit de facto a l'IA des exemple de ce qu'il devra produire pour le site de production.

**suite conversation:**
Ecris un fichier de test permettant de tester la fonction située dans exemple.mjs. Ne modifie aucun autre fichier/dossier.

**réponse:**
Ecris un fichier de test permettant de tester la fonction située dans exemple.mjs. Ne modifie aucun autre fichier/dossier.

```javascript
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const source = readFileSync(new URL('./exemple.mjs', import.meta.url), 'utf8');
const filtrer = runInNewContext(`${source}\nfiltrer;`, { console });

test('filtre les éléments de la catégorie choisie', () => {
  const science = { categorie: 'science' };
  const solidarite = { categorie: 'solidarite' };
  const resultat = filtrer([science, solidarite], 'science');

  assert.equal(resultat.length, 1);
  assert.equal(resultat[0], science);
});

test('toutes retourne une copie du tableau', () => {
  const items = [{ categorie: 'science' }, { categorie: 'solidarite' }];
  const resultat = filtrer(items, 'toutes');

  assert.notEqual(resultat, items);
  assert.deepEqual(Array.from(resultat), items);
});

test('une catégorie absente donne une liste vide', () => {
  assert.equal(filtrer([{ categorie: 'science' }], 'environnement').length, 0);
});

```