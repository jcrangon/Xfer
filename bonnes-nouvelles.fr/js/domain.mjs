export const CATEGORIES = ['science', 'solidarite', 'environnement'];

export function filtrerNouvelle(items, categorie) {
  if (categorie === 'toutes') return [...items];

  return items.filter((item) => item.categorie === categorie);
}

export function validerActualite(item) {
  if (item === null || typeof item !== 'object' || Array.isArray(item)) {
    throw new Error('Actualité : objet attendu');
  }

  for (const champ of ['titre', 'resume', 'datePublication', 'categorie', 'source', 'url']) {
    if (typeof item[champ] !== 'string' || item[champ].trim() === '') {
      throw new Error(`Actualité : champ ${champ} non vide attendu`);
    }
  }

  if (!CATEGORIES.includes(item.categorie)) {
    throw new Error('Actualité : catégorie inconnue');
  }

  if (!/^\d{4}-\d{2}-\d{2}$/.test(item.datePublication)) {
    throw new Error('Actualité : date au format AAAA-MM-JJ attendue');
  }
  const date = new Date(`${item.datePublication}T00:00:00Z`);
  if (Number.isNaN(date.valueOf()) || date.toISOString().slice(0, 10) !== item.datePublication) {
    throw new Error('Actualité : date inexistante');
  }

  const lienLocal = /^\.\/source\.html#\d+$/.test(item.url);
  let lienHttps = false;
  if (/^https:\/\//i.test(item.url) && !/\s/.test(item.url)) {
    try {
      lienHttps = new URL(item.url).protocol === 'https:';
    } catch (erreur) {
      if (!(erreur instanceof TypeError)) throw erreur;
    }
  }
  if (!lienLocal && !lienHttps) {
    throw new Error('Actualité : URL HTTPS ou lien local de démonstration attendu');
  }

  if (item.titre.length > 160) {
    throw new Error('Actualité : titre limité à 160 caractères');
  }
  if (item.resume.length > 800) {
    throw new Error('Actualité : résumé limité à 800 caractères');
  }

  return { ...item };
}

export function validerLot(lot) {
  if (lot === null || typeof lot !== 'object' || Array.isArray(lot)) {
    throw new Error('Lot : objet attendu');
  }
  if (lot.mode !== 'demo' && lot.mode !== 'reel') {
    throw new Error('Lot : mode demo ou reel attendu');
  }
  if (!Array.isArray(lot.items)) {
    throw new Error('Lot : items doit être un tableau');
  }

  const identifiants = new Set();
  const items = lot.items.map((item) => {
    const actualite = validerActualite(item);
    if (typeof actualite.id !== 'number' || !Number.isFinite(actualite.id)) {
      throw new Error('Lot : identifiant numérique fini attendu');
    }
    if (identifiants.has(actualite.id)) {
      throw new Error(`Lot : identifiant ${actualite.id} dupliqué`);
    }
    identifiants.add(actualite.id);
    return actualite;
  });

  return { mode: lot.mode, items };
}
