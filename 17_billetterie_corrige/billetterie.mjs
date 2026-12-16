export function calculerPrixBillet(prixBase, age, estEtudiant) {
if (!Number.isFinite(prixBase) || prixBase < 0) throw new Error('Prix de base invalide');
if (!Number.isInteger(age) || age < 0 || age > 120) throw new Error('Âge invalide');
if (typeof estEtudiant !== 'boolean') throw new Error('Statut étudiant invalide');
const taux = age < 12 ? 0.5 : estEtudiant ? 0.2 : 0;
return Math.round(prixBase * (1 - taux) * 100) / 100;
}
