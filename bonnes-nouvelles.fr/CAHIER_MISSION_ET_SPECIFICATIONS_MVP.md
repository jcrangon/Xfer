# Bonnes Nouvelles.fr — Cahier de mission et spécifications du MVP

**Version :** 1.0 — MVP pédagogique  
**Date :** 17 décembre 2026  
**Projet :** `bonnes-nouvelles.fr/`  
**Statut :** document de référence pour la conception, la réalisation et la recette

## 1. Cahier de mission

### 1.1. Contexte

Bonnes Nouvelles.fr est un site pédagogique qui permet de découvrir un ensemble de nouvelles positives. Le MVP (Minimum Viable Product) doit démontrer les fonctionnalités essentielles du futur site sans utiliser de véritables actualités, de fournisseur externe ni de service d'intelligence artificielle en production.

### 1.2. Mission

Concevoir, développer et tester une application web locale, simple et responsive qui présente trois nouvelles explicitement fictives et permet au visiteur de les filtrer par catégorie. L'application doit être capable de traiter une absence de données et de refuser des données incorrectes sans inventer d'information.

### 1.3. Objectifs

- Afficher trois nouvelles complètes à partir d'un fichier JSON local.
- Permettre une consultation et un filtrage simples sur ordinateur et téléphone.
- Garantir une présentation transparente du caractère fictif des nouvelles.
- Séparer clairement les données, les règles métier, la présentation et l'orchestration.
- Vérifier les comportements attendus au moyen de tests automatisés et d'une recette dans le navigateur.

### 1.4. Utilisateurs et responsabilités

| Acteur | Responsabilité dans le MVP |
| --- | --- |
| Visiteur | Consulte les cartes et sélectionne une catégorie. Aucun compte n'est nécessaire. |
| Développeur | Réalise les fonctionnalités, maintient les données fictives et les tests. |
| Responsable de recette | Vérifie les critères d'acceptation avant de prononcer la conformité du MVP. |

Le futur administrateur et le futur fournisseur d'actualités ne font pas partie des fonctionnalités à développer maintenant.

### 1.5. Livrables attendus

- Un site local exécutable dans un navigateur moderne.
- Le fichier de données JSON de démonstration.
- Les modules JavaScript de l'application.
- Les tests automatisés et le résultat de la recette manuelle.
- Ce document de référence qui pourra servir de contexte aux prompts de réalisation et aux revues de code.

## 2. Périmètre du MVP

### Inclus

- Une page unique avec titre, bandeau, filtre, zone de statut, zone d'erreur et zone de cartes.
- Trois nouvelles fictives : une de science, une de solidarité et une d'environnement.
- Une présentation par cartes, côte à côte sur ordinateur et empilées sur téléphone.
- Le filtrage par catégorie et le retour à l'ensemble des nouvelles.
- La gestion d'une liste vide et des données invalides.
- Une architecture modulaire en JavaScript natif.

### Hors périmètre

- Actualités réelles, collecte d'articles, scraping, API de presse ou génération de nouvelles par IA.
- Compte utilisateur, authentification, espace administrateur et commentaires.
- Base de données, serveur applicatif, appels à des services externes et clés privées.
- Framework front-end, bibliothèques tierces et dépendances npm.
- Publication sur Internet, nom de domaine effectivement réservé et hébergement de production.

## 3. Spécifications fonctionnelles

### SF-01 — Affichage des nouvelles

Au chargement de la page, l'application lit le fichier JSON local, contrôle son contenu puis affiche trois cartes si les trois nouvelles sont valides. Chaque carte contient au minimum :

- un titre ;
- un résumé ;
- une date de publication fictive ;
- le nom de la source fictive ;
- un lien vers l'adresse de source déclarée.

La catégorie est également disponible dans les données et peut être affichée sur la carte. Les liens de démonstration ne sont pas présentés comme des sources journalistiques réelles.

### SF-02 — Filtre par catégorie

Le filtre propose les choix suivants :

| Libellé visible | Valeur technique |
| --- | --- |
| Toutes | `toutes` |
| Science | `science` |
| Solidarité | `solidarite` |
| Environnement | `environnement` |

Le filtre initial vaut `toutes`. Lorsque l'utilisateur choisit Solidarité, seule la nouvelle de solidarité est affichée. Le choix Toutes rétablit les trois cartes. Le filtrage ne modifie pas les données d'origine et ne recharge pas la page.

### SF-03 — Liste vide

Si le fichier contient un tableau vide ou si aucun élément ne correspond au filtre sélectionné, la zone de cartes ne contient aucune carte et la page affiche exactement :

> Aucune nouvelle disponible

L'application ne crée jamais une nouvelle pour remplacer une donnée absente.

### SF-04 — Refus des données invalides

Les données sont contrôlées avant tout affichage. Si une nouvelle ne possède pas d'URL de source, présente une URL vide ou utilise une adresse non conforme au contrat, l'ensemble du jeu de données est refusé pour ce MVP.

L'application affiche un message d'erreur compréhensible, n'affiche pas de carte provenant du jeu refusé et ne fabrique pas d'URL de remplacement. Une erreur de lecture du fichier ou un JSON mal formé provoque également un état d'erreur, distinct d'une liste vide valide.

### SF-05 — Bandeau fictif

Un bandeau visible indique :

> Nouvelles fictives à but pédagogique

Il est présent dès le chargement de la page et reste visible lors d'un changement de filtre, d'une liste vide ou d'une erreur. Il n'est jamais supprimé par le code de rendu des cartes.

## 4. Contrat de données

Le fichier `data/nouvelles.json` contient un tableau d'objets. Les noms techniques ci-dessous constituent le contrat retenu pour le MVP.

| Champ | Type | Obligatoire | Règle |
| --- | --- | --- | --- |
| `id` | chaîne | Oui | Identifiant non vide et unique. |
| `titre` | chaîne | Oui | Titre non vide. |
| `resume` | chaîne | Oui | Résumé non vide. |
| `datePublication` | chaîne | Oui | Date calendaire valide au format `AAAA-MM-JJ`. |
| `categorie` | chaîne | Oui | `science`, `solidarite` ou `environnement`. |
| `source` | chaîne | Oui | Nom de source non vide. |
| `url` | chaîne | Oui | URL absolue dont le protocole est HTTP ou HTTPS. |

Le fichier de démonstration normal contient exactement trois objets valides, un par catégorie. La validation doit cependant accepter tout tableau valide, y compris le tableau vide, afin de permettre les scénarios de recette.

Les titres, résumés, dates et noms de source sont des données de démonstration. Des URL sous `example.invalid` peuvent être utilisées comme adresses fictives syntaxiquement valides. Aucune vérification réseau des URL n'est requise : les liens fictifs ne mènent pas à des articles réels. Le site ne doit effectuer aucun appel externe automatique pour charger ou valider ses données.

## 5. Règles métier

| Référence | Règle |
| --- | --- |
| RM-01 | Une nouvelle ne peut être affichée que si ses champs obligatoires sont valides. |
| RM-02 | Une nouvelle sans adresse de source invalide le jeu de données chargé. |
| RM-03 | `toutes` retourne une copie du tableau validé, sans filtrage des catégories. |
| RM-04 | Les autres catégories retournent uniquement les éléments correspondants, sans modifier le tableau d'origine. |
| RM-05 | Une liste vide est un état normal, distinct d'une erreur. |
| RM-06 | Aucune information manquante ne doit être inventée par l'application ou par l'IA. |
| RM-07 | Le bandeau fictif reste visible dans tous les états du MVP. |

## 6. Spécifications techniques

### 6.1. Technologies

- HTML5 sémantique pour la structure de la page.
- CSS natif pour la présentation responsive.
- JavaScript moderne, modules ES (`.mjs`), pour les comportements.
- JSON statique pour les données locales.
- Python utilisé uniquement comme serveur HTTP local de fichiers statiques, si disponible.
- Node.js et `node:test` pour exécuter les tests automatisés, sans installation de dépendances.

### 6.2. Architecture retenue

```text
bonnes-nouvelles.fr/
├── specs.md
├── index.html
├── styles.css
├── js/
│   ├── app.mjs
│   ├── domain.mjs
│   └── view.mjs
├── data/
│   └── nouvelles.json
└── tests/
    ├── app.test.mjs
    ├── domain.test.mjs
    └── view.test.mjs
```

Ce cahier peut être conservé sous son nom de livraison ou utilisé comme nouvelle version de `specs.md`, après validation par le responsable du projet.

| Fichier | Responsabilité |
| --- | --- |
| `specs.md` | Référence des exigences et critères de recette. |
| `index.html` | Structure de la page, bandeau permanent, filtre accessible, zones de statut, erreur et cartes ; charge le CSS et le module principal. |
| `styles.css` | Mise en forme lisible, contraste, disposition responsive et états de l'interface. |
| `js/app.mjs` | Chargement local du JSON, coordination de la validation, gestion des événements du filtre et déclenchement du rendu. |
| `js/domain.mjs` | Fonctions de validation et de filtrage indépendantes du DOM, de `fetch` et de la présentation. |
| `js/view.mjs` | Affichage sécurisé des cartes et messages ; ne décide pas de la validité métier des données. |
| `data/nouvelles.json` | Trois nouvelles fictives conformes au contrat. |
| `tests/app.test.mjs` | Tests de l'orchestration, y compris erreurs de chargement, avec dépendances simulées. |
| `tests/domain.test.mjs` | Tests unitaires de validation et de filtrage. |
| `tests/view.test.mjs` | Tests des décisions de rendu et des messages à l'aide d'entrées ou d'adaptateurs simulés. |

### 6.3. Flux d'exécution

1. `index.html` initialise la structure et charge `app.mjs` comme module ES.
2. `app.mjs` récupère le fichier `data/nouvelles.json` via une requête locale et vérifie le succès du chargement.
3. `domain.mjs` valide le jeu de données. En cas d'erreur, `app.mjs` demande à `view.mjs` d'afficher l'erreur.
4. Si les données sont valides, `domain.mjs` applique le filtre courant.
5. `view.mjs` affiche les cartes ou le message de liste vide.
6. À chaque changement du filtre, les étapes 4 et 5 sont répétées à partir des données déjà validées.

`domain.mjs` ne dépend ni de `app.mjs` ni de `view.mjs`. Le module d'orchestration dépend du domaine et de la vue, et non l'inverse.

### 6.4. Exigences non fonctionnelles

- **Responsive :** trois cartes côte à côte lorsque la largeur le permet, une colonne sur téléphone, sans défilement horizontal involontaire.
- **Accessibilité :** un libellé associé au filtre, navigation clavier, contraste lisible et messages d'état accessibles (par exemple `role="status"` et `role="alert"`).
- **Sécurité :** traiter le contenu JSON comme des données non fiables ; utiliser des API DOM sûres pour écrire le texte, refuser les protocoles d'URL dangereux, ne jamais stocker de clé privée dans le front-end.
- **Maintenabilité :** responsabilités distinctes par module, fonctions métier testables et noms explicites.
- **Autonomie :** aucun CDN, police distante, bibliothèque externe, authentification ou API distante nécessaire au fonctionnement.

## 7. Backlog et critères d'acceptation

| ID | User story | Étant donné | Quand | Alors |
| --- | --- | --- | --- | --- |
| US-01 | En tant que visiteur, je veux consulter les nouvelles. | Trois nouvelles valides | Je charge la page | Trois cartes complètes sont affichées. |
| US-02 | En tant que visiteur, je veux choisir une catégorie. | Trois cartes, une par catégorie | Je sélectionne Solidarité, puis Toutes | Une carte de solidarité, puis trois cartes. |
| US-03 | En tant que visiteur, je veux comprendre l'absence de nouvelles. | Un tableau vide ou un filtre sans résultat | La page est rendue | Zéro carte et « Aucune nouvelle disponible ». |
| US-04 | En tant que visiteur, je veux être informé d'une erreur de données. | Une nouvelle sans URL | Le fichier est chargé | Le jeu de données est refusé, zéro carte, message d'erreur. |
| US-05 | En tant que visiteur, je veux savoir que les nouvelles sont inventées. | Le mode démonstration | Je charge la page ou change le filtre | Le bandeau reste visible en permanence. |

## 8. Plan de réalisation en cinq étapes

| Étape | Mission | Vérification avant de continuer |
| --- | --- | --- |
| 1 — Structure | Créer `index.html` avec les emplacements du MVP. | Le titre, le bandeau, le filtre et les zones prévues sont présents. |
| 2 — Présentation | Ajouter `styles.css` et vérifier la disposition avec des cartes provisoires. | La page reste lisible sur ordinateur et téléphone. |
| 3 — Données et affichage | Créer le JSON et les modules d'orchestration et de vue, puis afficher les données locales. | Les trois cartes complètes apparaissent. Le rendu définitif est soumis à la validation à l'étape suivante. |
| 4 — Domaine | Implémenter les fonctions de validation et de filtrage, puis les brancher à l'application. | Les cinq comportements de la spécification sont observables. |
| 5 — Tests et recette | Créer les trois fichiers de tests, exécuter les tests automatisés puis la recette navigateur. | Tous les tests prévus passent et les scénarios de recette sont conformes. |

Chaque étape est vérifiée avant de commencer la suivante. Les cartes provisoires sont supprimées dès que l'affichage du JSON fonctionne.

## 9. Plan de tests

### 9.1. Tests unitaires automatisés

| Test | Attendu |
| --- | --- |
| D01 — Valider trois objets complets | Jeu accepté. |
| D02 — Valider un tableau vide | Jeu accepté. |
| D03 — URL absente, vide ou protocole invalide | Jeu refusé. |
| D04 — Champ obligatoire manquant ou catégorie invalide | Jeu refusé. |
| D05 — Filtrer `solidarite` | Un résultat correspondant. |
| D06 — Filtrer `toutes` | Tous les éléments ; tableau distinct de l'original. |
| D07 — Filtrer un tableau sans correspondance | Tableau vide ; aucune mutation des données initiales. |
| A01 — Charger les données valides | Le rendu est déclenché avec les éléments validés et filtrés. |
| A02 — Simuler une erreur HTTP ou JSON invalide | Le rendu d'erreur est déclenché, sans affichage de données invalides. |
| A03 — Simuler un changement de filtre | Le domaine est consulté et le rendu est actualisé sans nouveau chargement. |
| V01 — Encapsuler le rendu des éléments valides | Une représentation de carte par élément avec les champs attendus. |
| V02 — Rendre une liste vide | Message exact « Aucune nouvelle disponible ». |
| V03 — Rendre une erreur | Message d'erreur et aucune carte obsolète ou invalide. |

Les tests de `app.mjs` et `view.mjs` devront être conçus pour fonctionner dans Node.js sans navigateur ni bibliothèque DOM, avec injection de dépendances ou adaptateurs simulés. Ils ne remplacent pas la recette visuelle dans un navigateur réel.

Depuis la racine du projet, en utilisant une version maintenue de Node.js :

```powershell
node --test
```

### 9.2. Recette manuelle dans le navigateur

| Scénario | Manipulation | Résultat requis |
| --- | --- | --- |
| R01 | Ouvrir la page avec le JSON initial. | Trois cartes complètes et bandeau fictif. |
| R02 | Sélectionner Solidarité, puis Toutes. | Une carte, puis trois cartes ; bandeau inchangé. |
| R03 | Remplacer temporairement le contenu JSON par `[]` et recharger. | Aucune carte ; message de liste vide. |
| R04 | Retirer provisoirement l'URL d'une fiche et recharger. | Refus du jeu ; erreur visible ; aucune carte. |
| R05 | Simuler un fichier JSON absent ou mal formé. | Message d'erreur ; bandeau toujours visible. |
| R06 | Tester un écran étroit et un écran large. | Mise en page lisible, sans chevauchement ni débordement. |
| R07 | Naviguer au clavier et changer le filtre. | Le filtre est accessible et les messages sont compréhensibles. |

Les manipulations modifiant le JSON sont faites sur une copie de travail ou avec sauvegarde préalable. Restaurer les trois données fictives valides après la recette.

## 10. Lancement local

Depuis le dossier `bonnes-nouvelles.fr` :

```powershell
python -m http.server 8000 --bind 127.0.0.1
```

Ouvrir `http://localhost:8000` dans le navigateur. Utiliser un serveur HTTP local plutôt que d'ouvrir directement `index.html` avec `file://`, afin de permettre le chargement des modules et du fichier JSON.

Aucun paquet Python supplémentaire, clé API, fichier `.env` ou service distant n'est nécessaire au MVP. Le serveur statique ne constitue pas un backend métier. Arrêter le serveur avec `Ctrl+C`.

## 11. Définition du MVP terminé (Definition of Done)

- [ ] Les cinq exigences fonctionnelles SF-01 à SF-05 sont satisfaites.
- [ ] Les trois cartes comportent toutes les informations obligatoires.
- [ ] Le filtre fonctionne sans recharger la page ni muter le tableau d'origine.
- [ ] Les listes vides et les erreurs sont correctement distinguées.
- [ ] Le bandeau fictif est visible dans tous les états.
- [ ] L'architecture convenue et la séparation des responsabilités sont respectées.
- [ ] Les tests automatisés passent avec `node --test`.
- [ ] La recette navigateur est réussie sur ordinateur et téléphone.
- [ ] Aucune dépendance externe, aucun secret et aucune véritable actualité n'ont été ajoutés.
- [ ] Les données de démonstration initiales sont restaurées et le site est lançable localement.

## 12. Consignes pour l'utilisation pédagogique de l'IA

- Lire ce document et les fichiers existants avant de proposer une modification.
- Respecter la progression : idéation, conception, réalisation, code et tests.
- Une demande de conception ne déclenche pas automatiquement une écriture de code.
- Ne modifier que les fichiers explicitement autorisés par la mission en cours.
- Ne pas introduire de fonctionnalité hors périmètre, de dépendance ou de fournisseur sans validation.
- Signaler une hypothèse non tranchée plutôt que d'inventer une règle métier.
- Présenter les fichiers modifiés, les tests réellement exécutés, leurs résultats et les éventuelles limites.

## 13. Évolutions ultérieures (hors MVP)

Une version future pourra remplacer le JSON fictif par un fournisseur d'articles réellement publiés, identifié et autorisé. Le choix du fournisseur, des droits d'utilisation, de la fréquence de mise à jour, des critères de positivité et de la gestion des secrets devra faire l'objet d'une nouvelle spécification. En cas d'absence de résultat ou d'erreur fournisseur, l'application affichera un message et ne demandera jamais à une IA d'inventer des nouvelles réelles.

## 14. Traçabilité de la consolidation

Ce cahier reprend `specs(1).md`, `prompt_ideation.md`, `prompt_conception.md`, `prompt_realisation.md` et `prompt_code.md`. Les précisions proposées pour rendre ces exigences testables sont le contrat des champs (`id`, `datePublication`, etc.), les règles de validité des URL et des dates, les états d'erreur de chargement, les exigences d'accessibilité, les modalités des tests sans DOM et le plan de recette. Ces précisions sont des décisions techniques pour le MVP, à valider avant développement. Aucun code applicatif n'est livré ni modifié par ce document.
