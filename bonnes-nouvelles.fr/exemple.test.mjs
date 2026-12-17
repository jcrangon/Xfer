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
