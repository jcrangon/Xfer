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
export function validerSpec(spec) {
if (typeof spec !== 'object' || spec === null || Array.isArray(spec)) throw new Error('Objet JSON attendu');
const estTexte = v => typeof v === 'string' && v.trim().length > 0 && v.length <= 250;
if (!estTexte(spec.titre) || !estTexte(spec.introduction)) throw new Error('Titre ou introduction invalide');
if (!Array.isArray(spec.sections) || spec.sections.length !== 3 ||
spec.sections.some(s => !s || !estTexte(s.titre) || !estTexte(s.texte))) {
throw new Error('Trois sections avec titre et texte sont exigées');
}
return spec;
}
