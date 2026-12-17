function filtrer(items, categorie) {
  if (categorie === 'toutes') return [...items];
  return items.filter(item => item.categorie === categorie);
}
const fiches = [{ categorie: 'science' }, { categorie: 'solidarite' }];
console.log(filtrer(fiches, 'science').length);
console.log(filtrer(fiches, 'toutes').length);
console.log(filtrer(fiches, 'environnement').length);
