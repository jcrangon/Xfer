export function simulerModele(prompt) {
const sujet = prompt.trim();
if (sujet.length < 8 || sujet.length > 160) throw new Error('Prompt : de 8 à 160 caractères');
return {
titre: `Découvrir : ${sujet.slice(0, 55)}`,
introduction: 'Cette page est une maquette obtenue sans appel à une API distante.',
sections: [
{ titre: 'Présentation', texte: `Sujet demandé : ${sujet}` },
{ titre: 'Points à vérifier', texte: 'Contrôler les faits avant publication.' },
{ titre: 'Étape suivante', texte: 'Relire le contenu et demander des ajustements.' }
]
};
}
export function validerSpec(spec) { throw new Error('À implémenter'); }
