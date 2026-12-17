import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { filtrerNouvelle, validerActualite, validerLot } from '../js/domain.mjs';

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

test('filtre les catégories sans modifier les données initiales', () => {
  const nouvelles = Object.freeze([...items]);
  const toutes = filtrerNouvelle(nouvelles, 'toutes');
  assert.deepEqual(toutes, items);
  assert.notStrictEqual(toutes, nouvelles);
  assert.deepEqual(filtrerNouvelle(nouvelles, 'solidarite'), [items[1]]);
  assert.deepEqual(filtrerNouvelle(nouvelles, 'inconnue'), []);
  assert.deepEqual(nouvelles, items);
});

test('filtre une liste vide et une catégorie sans correspondance', () => {
  assert.deepEqual(filtrerNouvelle([], 'toutes'), []);
  assert.deepEqual(filtrerNouvelle([], 'science'), []);
  assert.deepEqual(filtrerNouvelle([actualite], 'solidarite'), []);
});

test('refuse les champs absents, non textuels ou vides', () => {
  for (const champ of ['titre', 'resume', 'datePublication', 'categorie', 'source', 'url']) {
    for (const valeur of [undefined, null, 123, '']) {
      assert.throws(() => validerActualite({ ...actualite, [champ]: valeur }), new RegExp(champ));
    }
  }
});

test('refuse les dates hors calendrier et accepte les bornes calendaires', () => {
  for (const datePublication of ['2026-00-01', '2026-13-01', '2026-04-31', '2026-01-00', '1900-02-29']) {
    assert.throws(() => validerActualite({ ...actualite, datePublication }), /date/);
  }
  for (const datePublication of ['2026-01-01', '2026-12-31', '2000-02-29']) {
    assert.doesNotThrow(() => validerActualite({ ...actualite, datePublication }));
  }
});

test('refuse les URL manquantes, mal formées ou non autorisées', () => {
  for (const url of ['', ' ', 'https://exemple invalide.fr', '//example.invalid', './source.html#', './source.html#1x']) {
    assert.throws(() => validerActualite({ ...actualite, url }));
  }
});

test('refuse tout le lot lorsqu’une fiche est invalide', () => {
  const lot = { mode: 'demo', items: [actualite, { ...items[1], url: '' }] };
  assert.throws(() => validerLot(lot), /url/);
  assert.equal(lot.items.length, 2);
});

test('valide les nouvelles sans modifier les objets d’origine', () => {
  const entree = Object.freeze({ ...actualite });
  const resultat = validerActualite(entree);
  assert.deepEqual(resultat, entree);
  assert.notStrictEqual(resultat, entree);
  const lot = { mode: 'demo', items: Object.freeze([entree]) };
  const resultatLot = validerLot(lot);
  assert.deepEqual(resultatLot, lot);
  assert.notStrictEqual(resultatLot.items, lot.items);
  assert.notStrictEqual(resultatLot.items[0], entree);
});

test('refuse les identifiants manquants et dupliqués entre fiches distinctes', () => {
  const { id, ...sansId } = actualite;
  assert.throws(() => validerLot({ mode: 'demo', items: [sansId] }), /identifiant/);
  assert.throws(
    () => validerLot({ mode: 'demo', items: [actualite, { ...items[1], id }] }),
    /dupliqué/
  );
  assert.doesNotThrow(() => validerLot({ mode: 'demo', items: [actualite, items[1]] }));
});
