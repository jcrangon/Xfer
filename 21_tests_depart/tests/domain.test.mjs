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
