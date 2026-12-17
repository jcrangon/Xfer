import { readFile } from 'node:fs/promises';
import { validerLot, validerActualite } from './public/domain.mjs';

const fichier = new URL('./public/data/demo.json', import.meta.url);
const lot = JSON.parse(await readFile(fichier, 'utf8'));
console.log('Lot accepté :', validerLot(lot).items.length);
const fiche = { ...lot.items[0], url: '' };
try {
  validerActualite(fiche);
} catch (erreur) {
  console.log('Fiche refusée :', erreur.message);
}
