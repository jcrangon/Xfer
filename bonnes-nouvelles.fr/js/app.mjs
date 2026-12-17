import { filtrerNouvelle, validerLot } from './domain.mjs';

const cartes = document.querySelector('#cartes');
const filtre = document.querySelector('#categorie');
const statut = document.querySelector('#statut');
const erreur = document.querySelector('#erreur');

const chemins = new Map([
  ['demo', 'http://127.0.0.1:3030/api/nouvelles'],
  ['vide', './data/vide.json'],
  ['invalide', './data/invalide.json'],
  ['absent', './data/absent.json'],
  ['injection', './data/injection.json'],
]);

let nouvelles = [];

function ajouterTexte(parent, balise, texte, classe) {
  const element = document.createElement(balise);
  element.textContent = texte;
  if (classe) element.className = classe;
  parent.append(element);
  return element;
}

function afficher() {
  cartes.replaceChildren();
  const visibles = filtrerNouvelle(nouvelles, filtre.value);

  if (visibles.length === 0) {
    statut.textContent = 'Aucune nouvelle disponible';
    return;
  }

  for (const item of visibles) {
    const carte = document.createElement('article');
    carte.className = 'carte';
    ajouterTexte(carte, 'p', item.categorie, 'categorie');
    ajouterTexte(carte, 'h3', item.titre);
    ajouterTexte(carte, 'p', item.resume);
    ajouterTexte(carte, 'p', `${item.datePublication} · ${item.source}`, 'meta');
    const lien = ajouterTexte(carte, 'a', 'Consulter la source');
    lien.setAttribute('href', item.url);
    cartes.append(carte);
  }

  statut.textContent = `${visibles.length} nouvelle${visibles.length > 1 ? 's' : ''} affichée${visibles.length > 1 ? 's' : ''}`;
}

async function charger() {
  filtre.disabled = true;
  cartes.replaceChildren();
  erreur.textContent = '';
  statut.textContent = 'Chargement…';

  try {
    const cas = new URLSearchParams(location.search).get('cas') ?? 'demo';
    const chemin = chemins.get(cas);
    if (!chemin) throw new Error('Cas de démonstration inconnu');

    const reponse = await fetch(chemin, { cache: 'no-store' });
    if (!reponse.ok) throw new Error(`Chargement impossible (HTTP ${reponse.status})`);
    const donnees = await reponse.json();
    const lot = Array.isArray(donnees) ? { mode: 'demo', items: donnees } : donnees;
    nouvelles = validerLot(lot).items;
    afficher();
    filtre.disabled = false;
  } catch (cause) {
    nouvelles = [];
    cartes.replaceChildren();
    statut.textContent = '';
    erreur.textContent = `Erreur de données : ${cause instanceof Error ? cause.message : String(cause)}`;
  }
}

filtre.addEventListener('change', afficher);
charger();
