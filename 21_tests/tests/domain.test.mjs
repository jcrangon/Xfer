import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { validerActualite, validerLot, filtrerNouvelles }
  from '../public/domain.mjs';
const fichier = new URL('../public/data/demo.json', import.meta.url);
const lot = JSON.parse(await readFile(fichier, 'utf8'));
const article = lot.items[0];
test('trois cartes alimentables depuis le jeu valide', () => {
  assert.equal(validerLot(lot).items.length, 3);
});
test('filtre solidarité', () => {
  assert.deepEqual(
    filtrerNouvelles(lot.items, 'solidarite').map(x => x.id),
    ['demo-001']
  );
  assert.equal(filtrerNouvelles(lot.items, 'toutes').length, 3);
  assert.equal(lot.items.length, 3);
});
test('lot vide autorisé et filtre vide', () => {
  assert.deepEqual(validerLot({mode:'demo',items:[]}).items, []);
  assert.deepEqual(filtrerNouvelles([], 'science'), []);
});
test('refuse une URL absente', () => {
  assert.throws(() => validerActualite({...article,url:''}), /url invalide/);
});
test('mode demo conservé', () => {
  assert.equal(validerLot(lot).mode,'demo');
});
test('Bloque URL javascript:', () => {
  assert.throws(() => validerActualite({...article,url:'javascript:alert(1)'}), /URL non autorisée/);
});
test('Bloque date impossible', () => {
  assert.throws(() => validerActualite({...article,datePublication:'2026-02-31'}), /date impossible/);
});
test('Refuse catégorie inconnue', () => {
  assert.throws(() => validerActualite({...article,categorie:'autre'}), /catégorie inconnue/);
});
test('Refuse ID dupliqué', () => {
  assert.throws(() => validerLot({mode:'demo',items:[article, article]}), /dupliqués/);
});
test('Refuse lot malformé', () => {
  assert.throws(() => validerLot({mode:'demo',items:null}), /tableau/);
});
test('Conserve le texte brut du titre (rendu à vérifier dans le navigateur)', () => {
  assert.equal(validerActualite({...article,titre:'<img src=x onerror=alert(1)>'}).titre,
  '<img src=x onerror=alert(1)>');
  // Le rendu doit utiliser textContent (vérification manuelle dans le navigateur).
});
