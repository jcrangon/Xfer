import test from 'node:test';
import assert from 'node:assert/strict';
import { creerSolution, estGroupeValide, estGrilleValide, nombreSolutions, genererPuzzle } from './sudoku.mjs';
test('solution 9x9 valide', () => assert.equal(estGrilleValide(creerSolution()), true));
test('refuse une ligne doublonnée', () => {
const g = creerSolution(); g[0][1] = g[0][0];
assert.equal(estGrilleValide(g), false);
});
test('refuse une colonne doublonnée', () => {
const g = creerSolution(); g[1] = [...g[0]];
assert.equal(estGrilleValide(g), false);
});
test('refuse un bloc doublonné', () => {
const g = Array.from({length:9}, (_,r) =>
    Array.from({length:9}, (_,c) => (r+c)%9+1));
assert.equal(estGrilleValide(g), false);
});
test('refuse un groupe avec nombre hors 1..9', () => {
assert.equal(estGroupeValide([1,2,3,4,5,6,7,8,10]), false);
});
test('un 0 est possible uniquement dans une grille partielle', () => {
const g = creerSolution(); g[0][0] = 0;
assert.equal(estGrilleValide(g, false), true);
assert.equal(estGrilleValide(g, true), false);
});
test('un puzzle garde une seule solution', () => {
const p = genererPuzzle(25);
assert.equal(nombreSolutions(p, 2), 1);
assert.ok(p.flat().filter(v => v === 0).length <= 25);
});
test('deux solutions ou plus ne sont pas une solution unique', () => {
const v = Array.from({length:9},()=>Array(9).fill(0));
assert.equal(nombreSolutions(v, 2), 2);
});
test('parametre non entier refuse', () => assert.throws(() => genererPuzzle(-1)));
