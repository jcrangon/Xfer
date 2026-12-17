import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';

const serveur = createServer(async (req, res) => {
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Access-Control-Allow-Origin', '*');
  if (req.method !== 'GET' || req.url !== '/api/nouvelles') {
    res.writeHead(404);
    res.end(JSON.stringify({ erreur: 'Route inconnue' }));
    return;
  }

  try {
  const fichier = new URL('./data/demo.json', import.meta.url);
  const texte = await readFile(fichier, 'utf8');
  res.writeHead(200);
  res.end(texte);
  } catch {
  res.writeHead(500);
  res.end(JSON.stringify({ erreur: 'Lecture impossible' }));
  }
});

serveur.listen(3030, '127.0.0.1', () => {
 console.log('API : port 3030');
});

