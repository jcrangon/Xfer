const saisie = '2026-02-31';
const date = new Date(`${saisie}T00:00:00Z`);
console.log('Acceptée :', !Number.isNaN(date.valueOf())
  && date.toISOString().slice(0, 10) === saisie);
