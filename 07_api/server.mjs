import { createServer } from 'node:http';

const lot = { mode: 'demo', items: [] };
const server = createServer((req, res) => {
  const ok = req.method === 'GET'
    && req.url === '/api/nouvelles';
  res.writeHead(ok ? 200 : 404, {
    'Content-Type': 'application/json; charset=utf-8'
  });
  const corps = ok ? lot : { erreur: 'Route inconnue' };
  res.end(JSON.stringify(corps));
});
server.listen(3030, '127.0.0.1', () => {
  console.log('API : port 3030');
});
