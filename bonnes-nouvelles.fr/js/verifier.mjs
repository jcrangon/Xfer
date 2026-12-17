import { readFile } from 'node:fs/promises';
import { validerLot, validerActualite } from './domain.mjs';
const fichier = new URL('../data/demo.json', import.meta.url);

const lot = JSON.parse(await readFile(fichier, 'utf8'));

console.log('Lot accepté :', validerLot({ mode: 'demo', items: lot }).items.length);
const fiche = { ...lot[0], url: '' };

try {
 validerActualite(fiche);
} catch (erreur) {
 console.log('Fiche refusée :', erreur.message);
}
