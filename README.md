# J3 V2 — DocuChat local

Python 3.10+ natif, VS Code, navigateur ; Docker uniquement pour Ollama et Qdrant. Réutiliser le projet j1_ia_v4 (mêmes ports et versions que J1). Suivre la conduite PDF, qui contient toutes les explications, listings et commandes. Les fichiers etapes/ sont à copier au moment indiqué dans atelier/ ; final/ est le corrigé formateur. Aucun pip install ni npm install. Ne distribuer que les étapes utiles pendant les exercices.

## Vérification hors modèle
Depuis final/ : `python -m unittest discover -s tests -v` puis `python server.py --simulation` ; ouvrir http://127.0.0.1:3000 et dans un autre terminal exécuter `python observer_http.py`. Mode simulation = règles et réponses écrites, pas un LLM.

## Mode réel
Préparer les services et les modèles avant la séance, conformément à la conduite. Depuis la racine : `python -m demos.10_probe`. Dans final/ : `python server.py` ; les modèles sont ceux de config.py. Le serveur reste local. Ctrl+C pour arrêter. Ne pas charger de données réelles : aucun contrôle d’accès individuel. La pertinence, la résistance à l’injection et les connexions réseau doivent être vérifiées sur le poste formateur.

Le modèle de chat et les embeddings réels, Docker, Qdrant, Windows et le navigateur n'ont pas été validés dans l’environnement de création. Les tests Python et l’API HTTP en simulation ont été exécutés. Qdrant est une démonstration complémentaire, non requise pour le TP final.
