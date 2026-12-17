import { validerLot, filtrerNouvelles } from './domain.mjs';

const liste = document.querySelector('#nouvelles');
const filtre = document.querySelector('#categorie');
const erreur = document.querySelector('#erreur');
const statut = document.querySelector('#statut');
const bandeau = document.querySelector('#bandeau-demo');
let nouvelles = [];

function ajouterTexte(parent, tag, texte, classe = '') {
  const element = document.createElement(tag);
  element.textContent = texte;
  if (classe) element.className = classe;
  parent.append(element);
  return element;
}

function afficher() {
  liste.replaceChildren();
  const visibles = filtrerNouvelles(nouvelles, filtre.value);
  if (visibles.length === 0) {
    ajouterTexte(liste, 'p',
      'Aucune nouvelle disponible pour ce filtre.', 'vide');
  }
  for (const item of visibles) {
    const article = document.createElement('article');
    article.className = 'carte';
    ajouterTexte(article, 'p', item.categorie, 'categorie');
    ajouterTexte(article, 'h2', item.titre);
    ajouterTexte(article, 'p', item.resume);
    ajouterTexte(article, 'p',
      `${item.source} · ${item.datePublication}`, 'meta');
    const lien = document.createElement('a');
    lien.href = item.url;
    lien.textContent = 'Consulter la source';
    lien.rel = 'noopener noreferrer';
    article.append(lien);
    liste.append(article);
  }
  statut.textContent = `${visibles.length} résultat(s) affiché(s)`;
}

export async function charger(url = './data/demo.json') {
  filtre.disabled = true;
  erreur.textContent = '';
  statut.textContent = 'Chargement…';
  try {
    const reponse = await fetch(url, { cache: 'no-store' });
    if (!reponse.ok) throw new Error(`HTTP ${reponse.status}`);
    const donnees = validerLot(await reponse.json());
    nouvelles = donnees.items;
    bandeau.hidden = donnees.mode !== 'demo';
    afficher();
    filtre.disabled = false;
  } catch (cause) {
    nouvelles = [];
    liste.replaceChildren();
    bandeau.hidden = false;
    statut.textContent = 'Chargement impossible';
    erreur.textContent = `Erreur de données : ${cause.message}`;
  }
}

filtre.addEventListener('change', afficher);
const cas = new URLSearchParams(location.search).get('cas');
const chemins = {
  vide: './data/vide.json', invalide: './data/invalide.json',
  absent: './data/absent.json', injection: './data/injection.json'
};
charger(Object.hasOwn(chemins, cas) ? chemins[cas] : './data/demo.json');
