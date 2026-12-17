# Specifications site "Bonnes Nouvelles!"

1. Si le fichier contient trois nouvelles correctes, le site affiche trois cartes avec titre, résumé,
date, nom de la source et lien

2. Si je choisis Solidarité, seule la nouvelle de solidarité reste à l’écran ; Toutes fait réapparaître
les trois.

3. Si la liste est vide, le site écrit « Aucune nouvelle disponible » ; il ne fabrique pas une nouvelle
pour remplir la page.

4. Si une nouvelle n’a pas d’adresse vers sa source, le programme refuse les données et affiche
une erreur

5. En mode démonstration, un bandeau dit que les nouvelles sont inventées, même lorsqu’on
change le filtre.

### Exercice: formulation d'un prompt a partir des specs
transformez « obtenir de vraies nouvelles » en une consigne compréhensible pour l’IA.
Vous n’avez pas encore choisi de journal ni de service. Que doit faire le site si aucune
information n’est disponible ?

**Corection**
Plus tard, le site pourra afficher des articles réellement publiés, venant
d’un service que nous avons choisi et autorisé. Chaque article doit avoir un titre, une date, un
nom de source et un lien. Si le service ne répond pas ou si aucun article n’est disponible, le site
affiche un message. Il ne demande jamais à l’IA d’inventer un article. Pour aujourd’hui, nous utiliserons seulement trois exemples clairement fictifs. 

