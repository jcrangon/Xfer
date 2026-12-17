# Charte graphique — Bonnes Nouvelles.fr

**Version :** 1.0  
**Thème :** Terre & Chocolat  
**Projet :** MVP pédagogique Bonnes Nouvelles.fr  
**Date :** 17 décembre 2026

## 1. Identité visuelle

L'identité graphique repose sur l'association d'un marron très sombre, rappelant le chocolat, et de marrons clairs, rappelant le caramel, le sable et la noisette. L'ensemble doit évoquer la chaleur, la confiance, la sérénité et l'optimisme.

### Principes directeurs

- Une esthétique éditoriale, chaleureuse et naturelle.
- Un fond principal marron clair et une typographie marron très sombre.
- Des cartes plus claires que l'arrière-plan général.
- Des en-têtes et boutons principaux chocolat, avec un texte crème.
- Une présentation épurée, lisible, cohérente et responsive.
- Aucun effet décoratif qui gêne la lecture ou la navigation.

## 2. Palette de couleurs

### Couleurs principales

| Couleur | Valeur HEX | Utilisation |
| --- | --- | --- |
| Chocolat intense | `#2B1A12` | En-tête, pied de page, titres principaux, survol des boutons |
| Cacao | `#4A2C1D` | Boutons principaux, liens et éléments interactifs |
| Brun profond | `#362319` | Texte courant, libellés, messages informatifs |
| Noisette | `#89694D` | Bordures décoratives et séparateurs |
| Caramel | `#C6A786` | Arrière-plan principal du site |
| Sable doré | `#DDBA91` | Bandeau fictif et zones informatives |
| Beige noisette | `#E5CDB2` | Fond des cartes et contrôles secondaires |
| Crème | `#FFF2DF` | Texte et pictogrammes sur fond chocolat ou cacao |

### Couleurs fonctionnelles

| État | Valeur HEX | Utilisation |
| --- | --- | --- |
| Succès | `#315744` | Confirmation sur fond beige noisette |
| Erreur | `#7E2722` | Message d'erreur sur fond beige noisette |
| Attention | `#7C3E14` | Avertissement et indicateur de focus sur fond clair |

Les couleurs fonctionnelles doivent être associées à des textes explicites. Le sens d'un état ne doit jamais reposer uniquement sur sa couleur.

## 3. Typographie

Utiliser uniquement des polices système afin de maintenir le fonctionnement local sans téléchargement externe.

| Élément | Police | Taille | Graisse |
| --- | --- | ---: | ---: |
| Nom du site | Georgia, serif | 40 px | 700 |
| Titre H1 | Georgia, serif | 32 px | 700 |
| Titre H2 | Georgia, serif | 26 px | 700 |
| Titre H3 | Georgia, serif | 20 px | 600 |
| Texte courant | Arial, sans-serif | 16 px | 400 |
| Boutons et filtres | Arial, sans-serif | 14 px | 600 |
| Date et source | Arial, sans-serif | 13 px | 400 |

- Interligne courant : `1.6`.
- Interligne des titres : environ `1.25`.
- Sur téléphone, réduire le nom du site à 32 px et le H1 à 28 px si nécessaire.
- Préférer les phrases courtes et les textes alignés à gauche.
- Le titre du site peut tenir lieu de logo typographique : aucun logo externe n'est nécessaire.

## 4. Structure générale de la page

```text
┌──────────────────────────────────────────┐
│ En-tête chocolat intense                 │
│ Bonnes Nouvelles.fr · texte crème        │
├──────────────────────────────────────────┤
│            Fond caramel                  │
│ ┌──────────────────────────────────────┐ │
│ │ Bandeau fictif · fond sable doré      │ │
│ └──────────────────────────────────────┘ │
│                                          │
│ Les bonnes nouvelles                     │
│ Filtre : Toutes / Science / ...          │
│ Zone de statut ou d'erreur               │
│                                          │
│ ┌──────────┐ ┌──────────┐ ┌──────────┐   │
│ │ Carte 1  │ │ Carte 2  │ │ Carte 3  │   │
│ │ Beige    │ │ Beige    │ │ Beige    │   │
│ └──────────┘ └──────────┘ └──────────┘   │
├──────────────────────────────────────────┤
│ Pied de page chocolat intense            │
└──────────────────────────────────────────┘
```

Cette structure ne modifie pas les cinq comportements fonctionnels définis dans `specs.md`.

## 5. Composants graphiques

### 5.1 En-tête

- Fond : chocolat intense `#2B1A12`.
- Texte : crème `#FFF2DF`.
- Nom du site clairement identifiable, avec une typographie Georgia en gras.
- Espacement vertical généreux de 24 à 32 px.
- Contenu aligné sur le conteneur principal.

### 5.2 Bandeau de démonstration

- Texte obligatoire : **Nouvelles fictives à but pédagogique**.
- Fond : sable doré `#DDBA91`.
- Texte : brun profond `#362319`.
- Arrondi : 8 px ; espacement intérieur : 16 px.
- Visible en permanence, y compris si le filtre ne retourne aucun résultat ou si le chargement échoue.
- Ne pas inclure le bandeau dans le conteneur de cartes réactualisé par JavaScript.

### 5.3 Filtre par catégorie

Le filtre doit rester compatible avec l'architecture du MVP, notamment avec un élément HTML `select` associé à un libellé visible.

| État | Fond | Texte |
| --- | --- | --- |
| Normal | `#E5CDB2` | `#362319` |
| Survol | `#DDBA91` | `#362319` |
| Option active / bouton actif si variante à boutons | `#4A2C1D` | `#FFF2DF` |
| Focus clavier | Anneau `#7C3E14` sur fond clair | Texte inchangé |

Les choix sont : Toutes, Science, Solidarité, Environnement. La valeur initiale est Toutes. La taille minimale du contrôle est de 44 px en hauteur. Les contrôles natifs peuvent conserver certaines apparences propres au système et au navigateur.

### 5.4 Cartes des nouvelles

- Fond : beige noisette `#E5CDB2`.
- Bordure décorative : 1 px, noisette `#89694D`.
- Arrondi : 12 px.
- Espacement intérieur : 24 px sur ordinateur, 16 px sur téléphone.
- Titre : chocolat intense, Georgia, 20 à 26 px selon le niveau du titre.
- Résumé : brun profond, Arial, 16 px.
- Date et source : brun profond, Arial, 13 px.
- Catégorie : libellé facultatif en cacao, éventuellement sur fond sable doré.
- Lien source : visible et explicite, sous la forme d'un lien texte ou d'un lien visuellement présenté comme un bouton. Conserver un élément HTML `a` pour la navigation.
- Ombre douce : `0 4px 12px rgba(43, 26, 18, 0.12)`.
- Ne pas masquer les résumés, dates, sources ou liens nécessaires aux critères d'acceptation.

Les images ne sont pas exigées par le MVP. Elles sont facultatives pour une version future et devront, le cas échéant, être locales, légendées si nécessaire et respecter le thème ainsi que les droits d'utilisation. Ne pas ajouter d'images distantes, de CDN ou de bibliothèque d'icônes.

### 5.5 Boutons et liens

| État | Fond | Texte |
| --- | --- | --- |
| Bouton principal | `#4A2C1D` | `#FFF2DF` |
| Survol principal | `#2B1A12` | `#FFF2DF` |
| Bouton secondaire | `#E5CDB2` | `#4A2C1D` |
| Lien sur fond clair | Transparent | `#4A2C1D`, souligné |
| Focus sur fond clair | Anneau `#7C3E14` | Texte inchangé |
| Focus sur fond sombre | Anneau `#FFF2DF` | Texte inchangé |

- Arrondi : 8 px.
- Hauteur minimale recommandée : 44 px.
- Espacement intérieur horizontal : 16 px.
- Les boutons secondaires possèdent une bordure cacao pour rester identifiables.
- Conserver une indication visuelle du focus distincte du survol.
- Ne pas créer de bouton ou de lien sans fonction.

### 5.6 Messages et états de l'interface

| État | Fond | Texte | Comportement |
| --- | --- | --- | --- |
| Liste vide | `#DDBA91` | `#362319` | Affiche exactement « Aucune nouvelle disponible » |
| Erreur de données | `#E5CDB2` | `#7E2722` | Affiche une erreur explicite et aucune carte invalide |
| Chargement, si nécessaire | `#E5CDB2` | `#362319` | Informe l'utilisateur pendant la récupération locale |
| Confirmation, si nécessaire | `#E5CDB2` | `#315744` | Indique la réussite d'une action utile |

Les messages de confirmation et de chargement sont facultatifs s'ils ne sont pas utiles au parcours. Les états liste vide et erreur sont obligatoires. Le bandeau fictif reste visible dans chaque état.

### 5.7 Pied de page

- Même fond chocolat intense et même texte crème que l'en-tête.
- Texte simple : « Bonnes Nouvelles.fr — Projet pédagogique ».
- Hauteur et contenu adaptés à l'écran, sans éléments décoratifs superflus.

## 6. Design system : dimensions, rayons et espacements

| Propriété | Valeur |
| --- | ---: |
| Unité d'espacement | 4 px |
| Petit espacement | 8 px |
| Espacement standard | 16 px |
| Espacement entre cartes | 24 px |
| Espacement entre sections | 48 px |
| Arrondi des boutons | 8 px |
| Arrondi des cartes | 12 px |
| Arrondi des catégories | 999 px |
| Largeur maximale du contenu | 1200 px |
| Hauteur minimale des contrôles | 44 px |
| Bordures ordinaires | 1 px |
| Transition visuelle | 200 ms |

Les espacements extérieurs du conteneur sont de 16 px sur téléphone et de 24 à 32 px sur les écrans plus larges. Réserver les ombres aux cartes et éviter les ombres très foncées.

## 7. Responsive design

Adopter une approche mobile-first avec CSS Grid pour les cartes et, lorsque pertinent, Flexbox pour aligner les éléments de l'interface.

| Écran | Largeur | Disposition des cartes |
| --- | --- | --- |
| Téléphone | Moins de 768 px | Une colonne |
| Tablette | 768 à 1023 px | Deux colonnes |
| Ordinateur | À partir de 1024 px | Trois colonnes |

- Sur téléphone, le filtre peut occuper toute la largeur disponible.
- Les cartes s'adaptent à leur contenu et ne doivent pas avoir une hauteur fixe qui pourrait tronquer les textes.
- La date, le nom de la source et les liens longs doivent pouvoir revenir à la ligne.
- Aucun défilement horizontal involontaire.

## 8. Variables CSS de référence

Le futur fichier `styles.css` devra centraliser les composants de l'identité visuelle sous forme de propriétés personnalisées CSS. Voici le référentiel proposé ; il ne constitue pas encore le fichier CSS complet de l'application.

```css
:root {
    /* Identité chromatique */
    --color-primary: #2B1A12;
    --color-secondary: #4A2C1D;
    --color-background: #C6A786;
    --color-surface: #E5CDB2;
    --color-accent: #DDBA91;
    --color-border: #89694D;

    /* Textes */
    --color-text: #362319;
    --color-heading: #2B1A12;
    --color-text-inverse: #FFF2DF;

    /* États fonctionnels */
    --color-success: #315744;
    --color-error: #7E2722;
    --color-warning: #7C3E14;
    --color-focus: #7C3E14;

    /* Typographie */
    --font-heading: Georgia, serif;
    --font-body: Arial, sans-serif;
    --font-size-base: 16px;
    --line-height: 1.6;

    /* Espacements */
    --space-xs: 4px;
    --space-sm: 8px;
    --space-md: 16px;
    --space-lg: 24px;
    --space-xl: 32px;
    --space-xxl: 48px;

    /* Géométrie */
    --radius-sm: 4px;
    --radius-md: 8px;
    --radius-lg: 12px;
    --radius-full: 999px;
    --container-max-width: 1200px;

    /* Effets */
    --shadow-card: 0 4px 12px rgba(43, 26, 18, 0.12);
    --transition-duration: 200ms;
}
```

Utiliser `var(--nom-de-variable)` plutôt que répéter des valeurs HEX dans les règles des composants.

## 9. Accessibilité

### Contrastes vérifiés de la palette proposée

| Association | Ratio de contraste |
| --- | ---: |
| Chocolat `#2B1A12` sur caramel `#C6A786` | 7,36:1 |
| Brun `#362319` sur beige `#E5CDB2` | 9,71:1 |
| Crème `#FFF2DF` sur cacao `#4A2C1D` | 11,39:1 |
| Crème `#FFF2DF` sur chocolat `#2B1A12` | 15,10:1 |
| Brun `#362319` sur sable `#DDBA91` | 8,15:1 |
| Erreur `#7E2722` sur beige `#E5CDB2` | 6,23:1 |
| Succès `#315744` sur beige `#E5CDB2` | 5,32:1 |

Ces combinaisons de texte dépassent le seuil de 4,5:1 applicable au texte courant selon le critère de contraste WCAG AA. Cela ne constitue pas une déclaration de conformité de l'ensemble du futur site.

- Les libellés du filtre et des liens doivent être explicites.
- Le parcours doit être utilisable au clavier.
- Le focus doit être visible, même sur les boutons foncés.
- Les contrôles qui nécessitent une bordure identifiable utilisent le cacao plutôt que la bordure noisette décorative ; cette dernière est insuffisamment contrastée sur le fond caramel pour servir seule à identifier un contrôle.
- Associer les messages d'état à une sémantique adaptée (`role="status"`, `role="alert"`).
- Respecter le choix de réduction des animations de l'utilisateur (`prefers-reduced-motion`).
- Tester le zoom du navigateur et les petits écrans.

## 10. Intégration dans le projet

```text
bonnes-nouvelles.fr/
├── specs.md
├── charte-graphique.md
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

La charte complète les exigences fonctionnelles contenues dans `specs.md`. Elle ne change ni le contrat JSON ni les responsabilités des modules JavaScript.

## 11. Consignes aux développeurs et agents IA

Avant toute modification de l'interface :

1. Lire `specs.md` et `charte-graphique.md`.
2. Respecter le thème marron très sombre sur marron clair.
3. Réutiliser les variables CSS et les composants définis dans la charte.
4. Ne pas ajouter de framework, de dépendance, de ressources distantes ou de fonctionnalités hors du MVP.
5. Préserver les cinq comportements fonctionnels, les identifiants HTML utilisés par JavaScript et le bandeau fictif permanent.
6. Ne modifier que les fichiers explicitement autorisés par la mission.
7. Vérifier la lisibilité et la disposition sur ordinateur, tablette et téléphone.
8. Signaler toute variation de la charte proposée et les tests réellement effectués.

## 12. Recette graphique

- [ ] Le site utilise la palette Terre & Chocolat.
- [ ] Les couleurs sont centralisées dans les variables CSS.
- [ ] Les trois cartes sont complètes, lisibles et visuellement cohérentes.
- [ ] L'en-tête et le pied de page utilisent le fond chocolat et le texte crème.
- [ ] Le bandeau fictif est visible dans tous les états.
- [ ] Le filtre est facilement identifiable et accessible au clavier.
- [ ] Les messages vide et erreur sont distincts et lisibles.
- [ ] Les cartes sont organisées en une, deux ou trois colonnes selon la largeur.
- [ ] Aucun texte n'est coupé et aucun débordement horizontal involontaire n'apparaît.
- [ ] Les cinq exigences fonctionnelles sont toujours satisfaites.
- [ ] Aucun chargement de ressource graphique distante n'a été ajouté.
- [ ] Les contrôles interactifs possèdent des états normal, survol et focus visibles.

**Note de conception :** les valeurs de couleur, les choix typographiques, le système d'espacement et les points de rupture constituent les propositions graphiques retenues pour le thème. Les précisions d'accessibilité et de comportement des composants permettent leur mise en œuvre sans modifier le périmètre fonctionnel. La conformité finale doit être vérifiée sur l'application réalisée.
