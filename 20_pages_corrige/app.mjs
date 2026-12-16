import { simulerModele, validerSpec } from './logic.mjs';
const prompt = document.querySelector('#prompt');
const sortie = document.querySelector('#sortie');
const erreur = document.querySelector('#erreur');
const json = document.querySelector('#json');
function afficher(spec) {
sortie.replaceChildren();
const h1 = document.createElement('h1');
h1.textContent = spec.titre;
const intro = document.createElement('p');
intro.textContent = spec.introduction;
sortie.append(h1, intro);
for (const section of spec.sections) {
const bloc = document.createElement('section');
const titre = document.createElement('h2'); titre.textContent = section.titre;
const texte = document.createElement('p'); texte.textContent = section.texte;
bloc.append(titre, texte); sortie.append(bloc);
}
}
function executer(lecture) {
erreur.textContent = '';
try { afficher(validerSpec(lecture())); }
catch (e) { sortie.replaceChildren(); erreur.textContent = e.message; }
}
document.querySelector('#simuler').addEventListener('click', () => {
executer(() => { const spec = simulerModele(prompt.value); json.value = JSON.stringify(spec, null, 2); return spec; });
});
document.querySelector('#utiliser').addEventListener('click', () => {
executer(() => JSON.parse(json.value));
});

document.querySelector('#reel').addEventListener('click', async () => {
    erreur.textContent = 'Génération en cours…';
    try {
        const response = await fetch('/api/page', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({prompt: prompt.value})
        });
        const spec = await response.json();
        if (!response.ok) throw new Error(spec.error);
        json.value = JSON.stringify(spec, null, 2);
        executer(() => spec);
    } catch (e) {
        sortie.replaceChildren();
        erreur.textContent = e.message;
    }
});
