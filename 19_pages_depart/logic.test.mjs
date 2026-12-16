import test from 'node:test';
import assert from 'node:assert/strict';
import { simulerModele, validerSpec } from './logic.mjs';
test('prompt normal produit 3 sections',()=> {
const s = simulerModele('Un site pour un club de cinéma');
assert.equal(validerSpec(s).sections.length,3);
});
test('prompt trop court refuse',()=> assert.throws(()=>simulerModele('ok')));
test('JSON sans sections refuse',()=> assert.throws(()=>validerSpec({titre:'T',introduction:'I',sections:[]})));
test('texte HTML garde comme texte brut dans le modele',()=> {
const s=simulerModele('Une page sur <script>alert(1)</script>');
assert.match(s.sections[0].texte, /<script>/);
});
