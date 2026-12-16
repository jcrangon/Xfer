import test from 'node:test';
import assert from 'node:assert/strict';
import { calculerPrixBillet } from './billetterie.mjs';
test('tarif normal', () => assert.equal(calculerPrixBillet(20, 30, false),20));
test('tarif enfant', () => assert.equal(calculerPrixBillet(20, 10, false),10));
test('tarif etudiant', () => assert.equal(calculerPrixBillet(20, 21, true),16));
test('enfant prioritaire sur etudiant', () => assert.equal(calculerPrixBillet(20, 10, true),10));
test('parametres incorrects', () => assert.throws(() => calculerPrixBillet(-3, 21, false)));
