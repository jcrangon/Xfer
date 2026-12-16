# Bonnes Nouvelles — MVP v1
Visiteur : consulter et filtrer les cartes. Administrateur : choisir des sources autorisées. Fournisseur : livrer des données sourcées.
Chaque nouvelle contient id, titre, source, url HTTP(S), datePublication, categorie, resume. Le mode démonstration est explicitement fictif. Le modèle ne crée pas de faits ; il peut résumer les données fournies. Les secrets restent côté serveur. Interface responsive.
## Recette
1. Étant donné trois nouvelles valides, quand la page charge, alors trois cartes affichent titre, source, date et lien.
2. Étant donné deux catégories, quand on filtre Solidarité, alors seules ses cartes apparaissent.
3. Étant donné une liste vide, quand on charge, alors « aucune nouvelle disponible » apparaît sans carte inventée.
4. Étant donné une nouvelle sans URL, quand elle est validée, alors elle est rejetée avec diagnostic.
5. Étant donné le mode fictif, quand on charge, alors un bandeau « données fictives » est visible.
## Hypothèses ouvertes
Fournisseur réel, droits de réutilisation, fréquence de rafraîchissement, définition métier de positif, stratégie de panne. À décider J2.
