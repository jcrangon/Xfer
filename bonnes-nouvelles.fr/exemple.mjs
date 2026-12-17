function filtrer(items, categorie) {
  if (categorie === 'toutes') return [...items];

  return items.filter((item) => item.categorie === categorie);
}

const items = [
  { categorie: 'science' },
  { categorie: 'solidarite' },
];

console.log('science :', filtrer(items, 'science').length);
console.log('toutes :', filtrer(items, 'toutes').length);
console.log('environnement :', filtrer(items, 'environnement').length);
