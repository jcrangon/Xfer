import { filtrerNouvelles } from './public/domain.mjs';

const items = [
  { categorie: 'science' },
  { categorie: 'solidarite' }
];
console.log('Science :', filtrerNouvelles(items, 'science'));
console.log('Toutes :', filtrerNouvelles(items, 'toutes'));
console.log('Environnement :', filtrerNouvelles(items, 'environnement'));
console.log('Original :', items.length);
