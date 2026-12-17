const saisie = '2026-02-31';
const date = new Date(`${saisie}T00:00:00Z`);
console.log('Saisie :', saisie);
console.log('Date produite :', date.toISOString().slice(0, 10));
console.log('Date identique :', date.toISOString().slice(0, 10) === saisie);
