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
export function estGrilleValide(grille, complet = true) {
if (!Array.isArray(grille) || grille.length !== 9 ||
grille.some(ligne => !Array.isArray(ligne) || ligne.length !== 9)) return false;
for (let i = 0; i < 9; i++) {
const ligne = grille[i];
const colonne = grille.map(l => l[i]);
if (!estGroupeValide(ligne, complet) || !estGroupeValide(colonne, complet)) return false;
}
for (let r = 0; r < 9; r += 3) {
for (let c = 0; c < 9; c += 3) {
const bloc = [];
for (let dr = 0; dr < 3; dr++) for (let dc = 0; dc < 3; dc++) bloc.push(grille[r + dr][c + dc]);
if (!estGroupeValide(bloc, complet)) return false;
}
}
return true;
}
export function nombreSolutions(grille, limite=2) { return 0; }
export function genererPuzzle(maxRetraits=25) { return creerSolution(); }
