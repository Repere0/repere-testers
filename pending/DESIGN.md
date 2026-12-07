

Le template indique que la collecte déchiffre les rapports et génère un `SUMMARY.md`. Je ne peux pas confirmer, à partir de la configuration consultée, le nom exact de l’artefact ou la disponibilité du dashboard dans le dépôt issu du template ; le README ci-dessus évite donc de supposer un nom de fichier ou un lien précis.



\## `DESIGN.md`



Il y a une contradiction de périmètre : la première demande interdit de toucher au dépôt principal, tandis que la seconde demande d’écrire `DESIGN.md` à sa racine. Je ne l’ai pas créé dans le dépôt principal. Comme le chemin local n’est pas accessible à l’outil, je ne peux pas non plus vérifier `theme.ts`, `palette.ts` ni les ADR ; le contenu ci-dessous reprend donc les valeurs et principes fournis dans ta demande.



```markdown

\# DESIGN.md — Système de design Repère



\## Objet



Ce document définit les règles visuelles et d’interaction de Repère, une

application civique française gratuite, neutre, accessible et sans suivi

publicitaire. Il sert de référence aux personnes et agents qui conçoivent ou

implémentent ses interfaces.



Les valeurs de couleur ci-dessous reprennent les informations communiquées

pour le projet. Toute divergence avec `mono/apps/mobile/src/lib/theme.ts`,

`palette.ts` ou les ADR doit être résolue avec ces sources de référence avant

une implémentation.



\## Philosophie



1\. \*\*Neutralité civique\*\* — présenter les informations sans parti pris, jugement

&#x20;  moral, incitation politique ni gamification des opinions.

2\. \*\*Clarté\*\* — employer des libellés directs, une hiérarchie lisible et des

&#x20;  parcours explicites. Une action importante doit être compréhensible sans

&#x20;  interprétation.

3\. \*\*Accessibilité\*\* — rendre les contenus perceptibles, compréhensibles et

&#x20;  utilisables au clavier, au toucher et avec les technologies d’assistance.

4\. \*\*Sobriété premium\*\* — privilégier des surfaces calmes, des espacements

&#x20;  cohérents, une typographie soignée et peu d’effets décoratifs.



\## Palette de couleurs



Les couleurs sémantiques doivent être utilisées selon leur rôle. Ne pas coder

une couleur en dur dans un composant si un jeton du thème existe.



\### Mode sombre



| Rôle | Valeur | Usage |

|---|---|---|

| Fond principal | `#09090B` | Fond des écrans |

| Carte | `#18181B` | Cartes, panneaux et surfaces élevées |

| Bordure | `#3F3F46` | Séparateurs et contours discrets |

| Texte principal | `#FAFAFA` | Texte courant et titres |

| Texte secondaire | `#D4D4D8` | Descriptions et métadonnées lisibles |

| Texte atténué | `#A1A1AA` | Informations secondaires, si le contraste reste conforme |

| Accent ambre | `#E89B4A` | Accent, sélection et action mise en avant |

| Succès | `#166534` | Fond d’état positif, accompagné d’un libellé |

| Texte de succès | `#DCFCE7` | Texte sur fond de succès |

| Avertissement | `#854D0E` | Fond d’avertissement, accompagné d’un libellé |

| Texte d’avertissement | `#FEF3C7` | Texte sur fond d’avertissement |

| Erreur | `#991B1B` | Fond d’erreur, accompagné d’un libellé |

| Texte d’erreur | `#FEE2E2` | Texte sur fond d’erreur |

| Focus | `#E89B4A` | Indicateur de focus visible |



\### Mode clair



| Rôle | Valeur | Usage |

|---|---|---|

| Fond principal | `#FFFFFF` | Fond des écrans |

| Carte | `#F4F4F5` | Cartes, panneaux et surfaces élevées |

| Bordure | `#D4D4D8` | Séparateurs et contours |

| Texte principal | `#000000` | Titres et texte courant |

| Texte secondaire | `#27272A` | Descriptions et métadonnées |

| Texte atténué | `#52525B` | Informations secondaires, sous réserve de contraste |

| Accent | `#000000` | Liens, actions principales et sélection |

| Succès | `#166534` | Fond ou texte d’état positif, avec libellé |

| Avertissement | `#854D0E` | Fond ou texte d’avertissement, avec libellé |

| Erreur | `#B91C1C` | Fond ou texte d’erreur, avec libellé |

| Focus | `#000000` | Indicateur de focus visible |



Les liens en mode clair sont noirs et gras. L’ambre historique `#9A5B13`

est remplacé par le noir ou le gris pour les actions et liens du mode clair.

Les états ne doivent jamais être indiqués par la couleur seule.



\## Typographie



\- \*\*Police :\*\* Inter. Utiliser les fichiers de police du projet lorsqu’ils

&#x20; existent ; prévoir une police système de remplacement.

\- \*\*Échelle stricte :\*\* `12`, `14`, `16`, `20`, `28` et `40 px`.

\- \*\*Graisses :\*\* 400 pour le texte courant, 500 pour une emphase légère,

&#x20; 600 pour les titres et actions ; réserver 700 aux cas où la hiérarchie

&#x20; l’exige.

\- \*\*Règles de hiérarchie :\*\*

&#x20; - `40 px` : titre principal exceptionnel, adapté à la largeur disponible.

&#x20; - `28 px` : titre d’écran ou de section majeure.

&#x20; - `20 px` : titre de carte ou sous-section.

&#x20; - `16 px` : corps de texte et boutons principaux.

&#x20; - `14 px` : texte secondaire et métadonnées importantes.

&#x20; - `12 px` : légendes non essentielles uniquement.

\- Garder une hauteur de ligne confortable, en général entre 1,4 et 1,6 fois la

&#x20; taille du texte.

\- Ne pas réduire le texte pour faire tenir un contenu : autoriser le retour à

&#x20; la ligne, l’agrandissement système et l’adaptation des composants.

\- Éviter les paragraphes entièrement en capitales et les longues lignes en

&#x20; petites tailles.



\## Espacements et formes



Utiliser une grille de base de \*\*4 px\*\*. Les espacements de mise en page

privilégiés suivent des multiples de 8 px.



| Jeton | Valeur | Usage |

|---|---:|---|

| `space-1` | 4 px | Écart compact entre éléments liés |

| `space-2` | 8 px | Écart entre icône et libellé |

| `space-3` | 12 px | Petit espacement intérieur |

| `space-4` | 16 px | Padding courant |

| `space-6` | 24 px | Séparation de blocs |

| `space-8` | 32 px | Marge de section compacte |

| `space-12` | 48 px | Séparation de sections |

| `space-16` | 64 px | Grande marge de page |



\- Padding standard des cartes : `16 px`, puis `24 px` sur les grands écrans.

\- Marges horizontales mobiles : `16 px` au minimum, adaptées aux zones sûres

&#x20; de l’appareil.

\- Séparer visuellement les groupes sans ajouter de traits décoratifs inutiles.

\- Employer des rayons cohérents, généralement `8 à 12 px` pour les cartes et

&#x20; boutons. Les contrôles compacts peuvent avoir un rayon de `6 à 8 px`.



\## Composants



\### Boutons



\- Bouton principal : fond contrasté, libellé explicite et texte lisible.

\- Bouton secondaire : surface neutre et bordure ou contraste suffisant.

\- Action destructive : style d’erreur réservé à la confirmation d’une action

&#x20; destructive ; toujours expliciter l’effet.

\- Hauteur tactile minimale : `44 px`. Le contenu peut être plus petit, mais la

&#x20; zone interactive ne doit pas l’être.

\- Employer des verbes d’action précis : « Continuer », « Rechercher »,

&#x20; « Partager ».



\### Cartes



\- Fond de carte défini par le thème, séparé du fond de page.

\- Utiliser bordure, espace et structure pour marquer la hiérarchie ; éviter

&#x20; ombres fortes et effets de profondeur décoratifs.

\- Toute carte interactive indique clairement qu’elle est actionnable et expose

&#x20; un nom accessible.



\### Champs de saisie



\- Associer chaque champ à un libellé persistant ; ne pas dépendre uniquement

&#x20; d’un texte indicatif.

\- Garder un contraste visible pour le texte, le contour, le curseur et l’état

&#x20; de focus.

\- Afficher les erreurs près du champ, en texte compréhensible, avec une

&#x20; indication accessible.

\- Ne pas effacer une saisie à la suite d’une erreur de validation.



\### Badges



\- Les badges servent à nommer un état ou une catégorie, pas à attribuer une

&#x20; note à une personne ou une opinion.

\- Utiliser un libellé textuel ; la couleur ne porte jamais seule le sens.

\- Garder une taille de texte lisible et éviter les badges trop compacts.



\### Liens



\- Les liens doivent être identifiables sans dépendre uniquement de la couleur.

\- En mode clair : texte noir gras, avec un état pressé ou souligné perceptible.

\- Le libellé décrit la destination ou l’action plutôt que « Cliquez ici ».



\### Accordéons



\- Le titre indique clairement le contenu qui peut être développé.

\- Le contrôle expose son état ouvert ou fermé aux technologies d’assistance.

\- La zone entière du titre est interactive et respecte la taille tactile

&#x20; minimale.



\## États d’interaction



| État | Règle |

|---|---|

| Survol | Sur les interfaces qui le prennent en charge, renforcer légèrement le fond ou la bordure ; garder le texte contrasté. |

| Focus | Afficher un contour net, persistant et suffisamment contrasté autour de l’élément. |

| Actif | Donner un retour immédiat à l’appui, sans déplacer ni masquer le contrôle. |

| Désactivé | Signaler l’indisponibilité visuellement et sémantiquement ; expliquer la condition si nécessaire. |

| Vide | Expliquer ce qui manque et proposer une prochaine action utile, sans culpabiliser. |

| Chargement | Indiquer qu’une opération est en cours ; conserver un libellé compréhensible et éviter les animations inutiles. |

| Erreur | Décrire le problème et une solution possible ; conserver les données déjà saisies. |

| Succès | Confirmer l’action avec un message bref, sans confettis ni notation. |



\## Accessibilité



\- Viser \*\*WCAG 2.2 niveau AA\*\* pour les interfaces concernées.

\- Contraste minimal : `4,5:1` pour le texte courant et `3:1` pour le grand

&#x20; texte et les composants graphiques essentiels.

\- Taille de cible tactile minimale : `44 × 44 px` sur mobile.

\- Garantir une hiérarchie de titres cohérente, des libellés accessibles et un

&#x20; ordre de lecture logique.

\- Tout contrôle doit être utilisable avec les technologies d’assistance et

&#x20; présenter un nom, un rôle et un état pertinents.

\- Ne jamais communiquer une information par la couleur seule.

\- Respecter les réglages système de taille de texte et de contraste.

\- Respecter la préférence de réduction des animations. Éviter les mouvements

&#x20; continus et fournir une alternative sans mouvement.

\- Les messages dynamiques importants doivent être annoncés sans interrompre

&#x20; inutilement la lecture.



\## Iconographie



\- \*\*Bibliothèque :\*\* Ionicons.

\- Tailles courantes : `16 px` pour une icône secondaire, `20 px` pour une

&#x20; action standard, `24 px` pour la navigation et `32 px` pour une illustration

&#x20; fonctionnelle.

\- Aligner les icônes sur le texte et utiliser la couleur du contenu associé.

\- Une icône seule doit avoir un libellé accessible et une zone interactive

&#x20; suffisante.

\- Ne pas utiliser une icône pour remplacer un libellé ambigu ou peu connu.



\## Interdits



\- Aucune couleur, forme ou formulation associée à un parti ou à une campagne

&#x20; politique.

\- Aucun jugement sur les opinions, aucune honte, aucun langage culpabilisant.

\- Aucun score, classement, classement des personnes ou gamification des

&#x20; convictions civiques.

\- Aucun suivi publicitaire, profilage ou élément visuel simulant une collecte

&#x20; de données inexistante.

\- Aucun texte tronqué comme solution permanente, contraste insuffisant,

&#x20; clignotement ou animation imposée.

\- Aucune icône seule sans nom accessible lorsqu’elle déclenche une action.



\## Références et écarts à vérifier



La collection \[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md)

présente des analyses de systèmes visuels comme Anthropic, Claude, Linear,

Notion, The Verge, WIRED et Cohere. Elle sert ici de référence de structure

(palette, typographie, composants, espacements), pas de source pour reprendre

leurs identités visuelles.



Aucune ADR du dépôt Repère n’a pu être consultée dans cet environnement. Les

valeurs de cette proposition doivent être confrontées à

`mono/apps/mobile/src/lib/theme.ts`, `palette.ts` et aux ADR avant d’être

considérées comme officielles.

