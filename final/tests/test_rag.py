import unittest, json
from texte import decouper
from vecteurs import cosine, classer
from indexer import construire_index
from rag import demander, ABSENCE

class Tests(unittest.TestCase):
    def setUp(self):
        self.fragment = {'id':'accueil.txt#1', 'source':'accueil.txt',
                         'text':'Trois jours ouvrés.', 'embedding':[1,0]}
        self.index = [self.fragment]
        self.encoder = lambda t: [1,0]
        self.reponse = lambda p: json.dumps({
            'answer':'Trois jours.', 'citations':['accueil.txt#1']})

    def test_decoupage(self):
        f = decouper('x', 'un deux trois quatre cinq six', 4, 2)
        self.assertEqual([x['text'] for x in f],
                         ['un deux trois quatre', 'trois quatre cinq six'])

    def test_taille(self):
        with self.assertRaises(ValueError):
            decouper('x', 'a', 2, 2)

    def test_cosinus(self):
        self.assertEqual(cosine([1,0],[1,0]), 1)
        self.assertEqual(cosine([1,0],[0,1]), 0)
        self.assertEqual(cosine([0,0],[1,0]), 0)

    def test_dimension(self):
        with self.assertRaises(ValueError): cosine([1],[1,2])

    def test_classement(self):
        other = {'id':'b', 'embedding':[0,1]}
        self.assertEqual(classer([other, self.fragment],[1,0],1)[0]['id'],
                         'accueil.txt#1')

    def test_index(self):
        vus = []
        def encoder(t):
            vus.append(t)
            return [1,0]
        idx = construire_index([{'id':'x','text':'abc'}], encoder)
        self.assertEqual(vus, ['abc'])
        self.assertEqual(idx[0]['embedding'], [1,0])

    def test_absence_sans_generation(self):
        def interdit(p): self.fail('La génération ne doit pas être appelée')
        r = demander('menu ?', self.index, lambda t:[0,1], interdit)
        self.assertEqual(r['answer'], ABSENCE)
        self.assertEqual(r['sources'], [])

    def test_citation(self):
        def gen(p):
            self.assertIn('accueil.txt#1', p)
            return self.reponse(p)
        r = demander('durée ?', self.index, self.encoder, gen)
        self.assertEqual(r['citations'], ['accueil.txt#1'])
        self.assertEqual(r['answer'], 'Trois jours.')

    def test_question_vide(self):
        with self.assertRaises(ValueError):
            demander('', self.index, self.encoder, self.reponse)

    def test_citation_inventee(self):
        with self.assertRaisesRegex(ValueError, 'Citation inconnue'):
            demander('durée ?', self.index, self.encoder,
                     lambda p: '{"answer":"5","citations":["faux"]}')

    def test_json_invalide(self):
        with self.assertRaises(ValueError):
            demander('durée ?', self.index, self.encoder, lambda p:'texte')

    def test_question_longue(self):
        with self.assertRaises(ValueError):
            demander('a'*501, self.index, self.encoder, self.reponse)

if __name__ == '__main__':
    unittest.main()
