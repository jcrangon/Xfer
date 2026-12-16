// Exercice autonome : une solution valide, puis un puzzle à solution unique.
import { pathToFileURL } from 'node:url';
export function creerSolution() {
return Array.from({ length: 9 }, (_, r) =>
Array.from({ length: 9 }, (_, c) => (r * 3 + Math.floor(r / 3) + c) % 9 + 1)
);
}
export function estGroupeValide(valeurs, complet = true) {
if (valeurs.length !== 9 || valeurs.some(v => !Number.isInteger(v) || v < 0 || v > 9)) return false;
const chiffres = valeurs.filter(v => v !== 0);
return new Set(chiffres).size === chiffres.length && (!complet || chiffres.length === 9);
}
export function estGrilleValide(grille, complet=true) { return false; }
export function nombreSolutions(grille, limite=2) { return 0; }
export function genererPuzzle(maxRetraits=25) { return creerSolution(); }
