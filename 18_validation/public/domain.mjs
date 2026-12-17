export const CATEGORIES = ['science', 'solidarite', 'environnement'];

export function validerActualite(item) {
  if (!item || typeof item !== 'object' || Array.isArray(item)) {
    throw new Error('Actualité : objet attendu');
  }
  const champs = ['id', 'titre', 'resume', 'source', 'url',
    'datePublication', 'categorie'];
  for (const champ of champs) {
    if (typeof item[champ] !== 'string' || item[champ].trim() === '') {
      throw new Error(`Actualité : champ ${champ} invalide`);
    }
  }
  if (!CATEGORIES.includes(item.categorie)) {
    throw new Error('Actualité : catégorie inconnue');
  }
  if (!/^\d{4}-\d{2}-\d{2}$/.test(item.datePublication)) {
    throw new Error('Actualité : date au format AAAA-MM-JJ attendue');
  }
  const date = new Date(`${item.datePublication}T00:00:00Z`);
  if (Number.isNaN(date.valueOf()) ||
      date.toISOString().slice(0, 10) !== item.datePublication) {
    throw new Error('Actualité : date impossible');
  }
  const lienDemo = /^\.\/sources\.html#demo-[0-9]{3}$/.test(item.url);
  let lienHTTPS = false;
  try { lienHTTPS = new URL(item.url).protocol === 'https:'; }
  catch { /* Une adresse relative n'est pas une URL absolue. */ }
  if (!lienDemo && !lienHTTPS) {
    throw new Error('Actualité : URL non autorisée');
  }
  if (item.titre.length > 160 || item.resume.length > 800) {
    throw new Error('Actualité : texte trop long');
  }
  return { ...item };
}

export function validerLot(payload) {
  if (!payload || !['demo', 'reel'].includes(payload.mode)) {
    throw new Error('Lot : mode demo/reel obligatoire');
  }
  if (!Array.isArray(payload.items)) {
    throw new Error('Lot : items doit être un tableau');
  }
  const items = payload.items.map(validerActualite);
  if (new Set(items.map(item => item.id)).size !== items.length) {
    throw new Error('Lot : identifiants dupliqués');
  }
  return { mode: payload.mode, items };
}

export function filtrerNouvelles(items, categorie) {
  if (categorie === 'toutes') return [...items];
  if (!CATEGORIES.includes(categorie)) {
    throw new Error('Filtre inconnu');
  }
  return items.filter(item => item.categorie === categorie);
}
