export const CATEGORIES = ['science', 'solidarite', 'environnement'];

export function filtrerNouvelles(items, categorie) {
  if (categorie === 'toutes') return [...items];
  if (!CATEGORIES.includes(categorie)) {
    throw new Error('Filtre inconnu');
  }
  return items.filter(item => item.categorie === categorie);
}
