# Phase 3 — Propositions pour validation

Statut : propositions non appliquées aux images, aux agents ou à la charte.

## Orientation des cinq scènes

Les cinq PNG de `illustrations/scene/` portent une orientation EXIF égale à 1 (normale). L’application de `ImageOps.exif_transpose` en mémoire ne change aucun pixel : le problème est dans l’orientation du dessin stocké, pas dans une rotation EXIF attendue par le lecteur. L’inspection visuelle précédente montre les scènes de côté.

Correction proposée, après confirmation du sens : rotation orthogonale de 90° antihoraire des pixels dans de nouvelles copies PNG versionnées, sans interpolation, recadrage, agrandissement ou compression avec perte. Les dimensions seraient inversées : 845 × 677 pour la ferme, 507 × 380 pour chaque forêt, 876 × 657 pour Halloween. Confirmer le sens sur un aperçu avant tout enregistrement définitif. Préserver les originaux et les métadonnées pertinentes ; écrire une orientation normale cohérente dans les copies. Vérifier qu’une rotation inverse restitue exactement les pixels initiaux et consigner les nouvelles empreintes et filiations dans le registre. Un simple changement de DPI ne corrige ni l’orientation ni la définition. Aucune copie corrigée n’a été créée.

Fichiers concernés :

- `references/illustrations/scene/animaux_ferme_scene.png`
- `references/illustrations/scene/animaux_foret_scene_1.png`
- `references/illustrations/scene/animaux_foret_scene_2.png`
- `references/illustrations/scene/animaux_foret_scene_3.png`
- `references/illustrations/scene/halloween_scene.png`

## Définition et impression

Sans dimensions de placement ni exigence d’impression validée, aucun fichier ne peut être déclaré définitivement insuffisant. Le tableau donne une taille théorique à **300 pixels par pouce**, uniquement comme hypothèse de comparaison, sans en faire une règle de la charte. Calcul : pixels ÷ 300 × 2,54. Les valeurs correspondent aux axes stockés, à inverser après rotation des scènes. Les DPI inscrits dans certains fichiers (~96) sont une métadonnée, pas une mesure de qualité indépendante du placement.

| Fichier | Pixels | Taille à 300 ppp (cm) |
| --- | --- | --- |
| `references/couvertures/animaux_ferme_couverture.png` | 1055 × 1491 | 8.93 × 12.62 |
| `references/couvertures/animaux_forêt_couverture.png` | 1091 × 1442 | 9.24 × 12.21 |
| `references/couvertures/automne_couverture.png` | 1122 × 1402 | 9.50 × 11.87 |
| `references/couvertures/halloween_couverture.png` | 795 × 1123 | 6.73 × 9.51 |
| `references/illustrations/en-contexte/chiot_contexte.png` | 1254 × 1254 | 10.62 × 10.62 |
| `references/illustrations/en-contexte/gants_contexte.png` | 794 × 737 | 6.72 × 6.24 |
| `references/illustrations/en-contexte/pluie_contexte.png` | 794 × 734 | 6.72 × 6.21 |
| `references/illustrations/en-contexte/poirier_contexte.png` | 1254 × 1254 | 10.62 × 10.62 |
| `references/illustrations/scene/animaux_ferme_scene.png` | 677 × 845 | 5.73 × 7.15 |
| `references/illustrations/scene/animaux_foret_scene_1.png` | 380 × 507 | 3.22 × 4.29 |
| `references/illustrations/scene/animaux_foret_scene_2.png` | 380 × 507 | 3.22 × 4.29 |
| `references/illustrations/scene/animaux_foret_scene_3.png` | 380 × 507 | 3.22 × 4.29 |
| `references/illustrations/scene/halloween_scene.png` | 657 × 876 | 5.56 × 7.42 |
| `references/illustrations/solo/blaireau_solo.png` | 1536 × 1024 | 13.00 × 8.67 |
| `references/illustrations/solo/herisson_solo.png` | 1101 × 1429 | 9.32 × 12.10 |
| `references/illustrations/solo/hibou_solo.png` | 1254 × 1254 | 10.62 × 10.62 |
| `references/illustrations/solo/lapin_solo.png` | 1151 × 1367 | 9.75 × 11.57 |

Priorité de vérification : les trois `animaux_foret_scene_*.png` (380 × 507), puis `animaux_ferme_scene.png` (677 × 845), `halloween_scene.png` (657 × 876), `gants_contexte.png` (794 × 737) et `pluie_contexte.png` (794 × 734). Pour une scène occupant une grande partie de page, ces définitions sont particulièrement limitées.

Les quatre couvertures (795–1122 pixels de large, 1123–1491 de haut) sont toutes en dessous d’un A4 à 300 ppp (~2480 × 3508 pixels), si ce scénario est retenu. Les six autres illustrations (quatre solo, chiot et poirier) ne doivent pas non plus être présumées adaptées à une pleine page : leur taille de placement reste à vérifier dans le tableau.

Action proposée : demander les exports ou sources de meilleure définition pour les usages dépassant ces tailles, ou convenir d’un placement plus petit. Ne pas agrandir artificiellement les fichiers, les étirer, ni promettre de restaurer les détails absents.

## Registre préparé

`references/manifest.json` contient les 17 références avec identifiant, catégorie, chemin réel depuis la racine du dépôt, format, dimensions, empreinte SHA-256, orientation EXIF et DPI disponibles. Chaque statut est `pending_validation` ; preuve et périmètre restent null, faute de validation individuelle explicite documentée.

Pour une validation future, consigner `validation_status: "validated"`, une `validation_evidence` retraçant la confirmation humaine (référence de message ou document et date), et `validation_scope` précisant les usages autorisés. La validation porte sur les octets identifiés par l’empreinte ; elle ne doit pas être transférée automatiquement à une version différente. Les identifiants existants devront rester stables lors des ajouts.

## Ajouts proposés aux instructions — non appliqués

### AGENTS.md — Direction artistique et préparation

Ajouter :

> Consulter `references/README.md` et `references/manifest.json` avant de sélectionner les références. Ne transmettre comme modèles que les entrées `validated` dont l’empreinte, la preuve de validation et le périmètre correspondent au brief. Fournir à chaque agent les identifiants, chemins exacts, empreintes et confirmations humaines applicables. Si une référence est absente, modifiée, inaccessible ou en attente de validation, demander un arbitrage ; sa présence dans le dépôt ne vaut pas approbation.

### illustrator.toml — developer_instructions

Ajouter :

> Lire `references/README.md` et `references/manifest.json`. Vérifier les entrées fournies par l’orchestrateur, leur statut `validated`, la preuve, le périmètre et l’empreinte des fichiers avant de les utiliser comme modèles. Consulter réellement les images. En cas d’écart ou de validation manquante, signaler le blocage sans sélectionner une autre référence de sa propre initiative. Reporter les identifiants, chemins et empreintes des références effectivement utilisées dans la traçabilité de génération. Ne pas modifier leur validation.

### art_reviewer.toml — developer_instructions

Ajouter :

> Lire `references/README.md` et `references/manifest.json`. Vérifier que les références du brief sont `validated` pour le périmètre demandé, avec preuve humaine et empreinte correspondante, et ouvrir les images pour la comparaison. Si une référence indispensable manque ou n’est pas validée, retourner `HUMAN_REVIEW` en explicitant le point non vérifiable. Identifier les références réellement examinées par leur identifiant, chemin et empreinte dans le rapport. Ne jamais attribuer ni modifier une validation humaine.

### layout_designer.toml — developer_instructions

Ajouter :

> Consulter `references/README.md` et `references/manifest.json` pour les références de couverture ou de composition citées dans le brief ; vérifier leur validation et leur périmètre. Le registre des références ne remplace ni la validation humaine des illustrations à intégrer ni l’autorisation de modifier les documents Canva. Les illustrations de couverture sans texte ne remplacent pas les modèles Canva approuvés.

### references/README.md

Après validation du dispositif, ajouter un renvoi explicite vers `manifest.json` comme registre de sélection, expliquer `pending_validation` et `validated`, et conserver l’inventaire comme constat technique sans portée d’approbation artistique.

## Charte graphique — remplacement proposé, non appliqué

Dans « Composition et complexité », remplacer uniquement le bloc « Deux types d’illustrations » par :

> **Trois catégories d’illustrations :**
>
> - **Solo (`solo`) :** sujet principal isolé, sans décor superflu.
> - **En contexte (`en-contexte`) :** sujet ou mot principal mis en situation, avec des éléments de contexte utiles à son identification.
> - **Scène (`scene`) :** composition d’ensemble montrant plusieurs sujets ou interactions autour d’un thème commun.
>
> Le brief précise la catégorie, le sujet ou thème à représenter et les références validées applicables. Le nombre de sujets ne fixe pas à lui seul une catégorie ; les cas ambigus font l’objet d’un arbitrage humain. Cette distinction n’autorise aucune complexité ou densité supplémentaire au-delà des règles validées.

Dans « Formats de création », proposition pour éviter une règle implicite sur la nouvelle catégorie :

> - Solo : ratio 1:1 lorsque prévu dans le brief.
> - En contexte : ratio 4:3 lorsque prévu dans le brief.
> - Scène : ratio et orientation à préciser et à valider dans le brief ; aucun format par défaut n’est ajouté.

Ces propositions n’arbitrent ni textures, ni hachures, ni nuances. Les divergences déjà relevées restent à décider humainement. La mise en cohérence de l’en-tête de validation de la charte peut être traitée séparément sans assimiler la validation de la charte à celle de chaque référence.

## Vérifications et limites

Le registre est un JSON parsable et ses chemins, dimensions et empreintes sont vérifiés contre les 17 PNG présents. Aucun statut `validated` n’est attribué. Il s’agit d’un contrat documentaire, sans mécanisme automatique de blocage ou de validation JSON Schema installé. Aucune image, instruction d’agent ou charte n’a été modifiée ; aucune publication n’a été effectuée.
