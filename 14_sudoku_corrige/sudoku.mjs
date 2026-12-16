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
export function nombreSolutions(grille, limite = 2) {
if (!estGrilleValide(grille, false)) return 0;
const copie = grille.map(ligne => [...ligne]);
let solutions = 0;
function chercher() {
if (solutions >= limite) return;
let meilleur = null;
for (let r = 0; r < 9; r++) for (let c = 0; c < 9; c++) {
if (copie[r][c] !== 0) continue;
const candidats = [];
for (let n = 1; n <= 9; n++) {
copie[r][c] = n;
if (estGrilleValide(copie, false)) candidats.push(n);
}
copie[r][c] = 0;
if (!meilleur || candidats.length < meilleur.candidats.length) meilleur = { r, c, candidats };
if (candidats.length === 0) return;
}
if (!meilleur) { solutions++; return; }
for (const n of meilleur.candidats) {
copie[meilleur.r][meilleur.c] = n;
chercher();
copie[meilleur.r][meilleur.c] = 0;
if (solutions >= limite) return;
}
}
chercher();
return solutions;
}
export function genererPuzzle(maxRetraits = 25) {
if (!Number.isInteger(maxRetraits) || maxRetraits < 0 || maxRetraits > 81) {
throw new Error('Nombre de retraits invalide');
}
const puzzle = creerSolution().map(ligne => [...ligne]);
let retraits = 0;
for (let r = 0; r < 9 && retraits < maxRetraits; r++) {
for (let c = 0; c < 9 && retraits < maxRetraits; c++) {
const valeur = puzzle[r][c];
puzzle[r][c] = 0;
if (nombreSolutions(puzzle, 2) === 1) retraits++;
else puzzle[r][c] = valeur;
}
}
return puzzle;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
const solution = creerSolution();
const puzzle = genererPuzzle(25);
console.log('Solution valide :', estGrilleValide(solution));
console.log('Puzzle unique :', nombreSolutions(puzzle) === 1);
console.table(puzzle);
}
