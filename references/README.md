# NativeTalking — Références visuelles

Ce répertoire rassemble les références visuelles pour la création et le contrôle qualité des carnets, en complément de la charte graphique et du brief de chaque carnet.

## Catégories et utilisation

| Dossier | Contenu observé et utilisation après validation |
| --- | --- |
| `illustrations/solo/` | Sujets isolés, sans décor : références pour l’apparence du sujet, ses proportions et ses contours. |
| `illustrations/en-contexte/` | Sujet ou mot mis en situation : références pour son identification et son rapport à un décor. |
| `illustrations/scene/` | Scènes d’ensemble avec plusieurs sujets : références pour les interactions et la composition globale. |
| `couvertures/` | Illustrations en couleur destinées aux couvertures : références d’ambiance, de palette et de composition. Les fichiers actuels ne montrent pas la typographie ni les mentions de marque. |

La charte distingue `solo`, `en-contexte` et `scene`. Le brief précise le type attendu et les références pertinentes ; les cas ambigus entre catégories font l’objet d’un arbitrage humain. Ces catégories n’autorisent aucune complexité supplémentaire. Les ratios des images présentes ne constituent pas des formats de production imposés.

Les quatre fichiers `.gitkeep` conservent les dossiers dans Git ; ce ne sont pas des références artistiques.

## Validation et transmission aux agents

Seules les références explicitement validées par l’utilisateur peuvent servir de modèles artistiques. Leur présence ici, leur ouverture réussie et cet inventaire ne constituent aucune validation artistique.

Pour chaque référence sélectionnée, l’orchestrateur doit transmettre à l’illustrateur et au contrôleur qualité son chemin exact, sa version identifiable (par exemple commit ou empreinte du fichier), la confirmation humaine correspondante et son périmètre d’application (carnet, collection, usage). Aucune validation individuelle de ces 17 fichiers n’a été établie lors de cet audit.

Consulter une image réellement accessible avant de l’utiliser ou de la comparer. Une référence inaccessible ou une contradiction avec le brief ou les règles validées doit être signalée à l’orchestrateur pour arbitrage, sans interprétation artistique nouvelle. Les trois sous-agents consultent explicitement ce README et le registre avant d’utiliser les références applicables ; ils ne doivent pas simuler leur consultation.

## Registre et portée des validations

[`manifest.json`](manifest.json) recense les références artistiques. Ses chemins partent de la racine du dépôt. `validation_status: pending_validation` interdit l’utilisation comme modèle validé ; `validated` exige une confirmation humaine documentée dans `validation_evidence`, un périmètre dans `validation_scope` et une empreinte `sha256` correspondant au fichier exact. Un statut seul ne suffit pas. Tous les statuts actuels restent `pending_validation`.

Une référence artistique validée sert de modèle dans le périmètre approuvé. Elle ne valide pas les illustrations produites à partir d’elle. Une illustration de production doit réussir le contrôle qualité puis recevoir une approbation humaine portant sur sa version exacte. Son intégration dans Canva exige en plus une autorisation explicite pour les documents et opérations concernés. Le registre des références ne remplace aucune de ces étapes et n’est pas un registre des livrables de production.

## Inventaire constaté le 12 novembre 2026

État examiné : `main` au commit `5f6a563`. Dimensions largeur × hauteur en pixels du fichier stocké, sans rotation ni redimensionnement. Les 17 images ont été décodées intégralement avec Pillow, puis ouvertes avec l’outil d’inspection visuelle. Ce contrôle d’accès ne certifie ni leur conformité artistique ni leur aptitude à l’impression.

| Fichier (chemin relatif à `references/`) | Format | Dimensions |
| --- | --- | --- |
| `couvertures/animaux_ferme_couverture.png` | PNG | 1055 × 1491 |
| `couvertures/animaux_forêt_couverture.png` | PNG | 1091 × 1442 |
| `couvertures/automne_couverture.png` | PNG | 1122 × 1402 |
| `couvertures/halloween_couverture.png` | PNG | 795 × 1123 |
| `illustrations/en-contexte/chiot_contexte.png` | PNG | 1254 × 1254 |
| `illustrations/en-contexte/gants_contexte.png` | PNG | 794 × 737 |
| `illustrations/en-contexte/pluie_contexte.png` | PNG | 794 × 734 |
| `illustrations/en-contexte/poirier_contexte.png` | PNG | 1254 × 1254 |
| `illustrations/scene/animaux_ferme_scene.png` | PNG | 677 × 845 |
| `illustrations/scene/animaux_foret_scene_1.png` | PNG | 380 × 507 |
| `illustrations/scene/animaux_foret_scene_2.png` | PNG | 380 × 507 |
| `illustrations/scene/animaux_foret_scene_3.png` | PNG | 380 × 507 |
| `illustrations/scene/halloween_scene.png` | PNG | 657 × 876 |
| `illustrations/solo/blaireau_solo.png` | PNG | 1536 × 1024 |
| `illustrations/solo/herisson_solo.png` | PNG | 1101 × 1429 |
| `illustrations/solo/hibou_solo.png` | PNG | 1254 × 1254 |
| `illustrations/solo/lapin_solo.png` | PNG | 1151 × 1367 |

Bilan : 4 sujets isolés, 4 illustrations en contexte, 5 scènes et 4 couvertures. Aucun doublon exact détecté par empreinte SHA-256 des fichiers ni par comparaison des empreintes des pixels décodés en RGBA. Les variantes et sujets récurrents ne sont pas automatiquement des doublons.

## Points à clarifier avant utilisation en production

- Les cinq fichiers de `illustrations/scene/` s’affichent de côté dans l’outil d’inspection. Confirmer l’orientation voulue avant intégration ; aucune rotation n’a été effectuée.
- Les trois scènes de forêt mesurent 380 × 507 pixels. Vérifier leur aptitude au format final ; aucune résolution minimale n’est encore définie dans la charte. Les autres fichiers ont également des dimensions et ratios variés : ne pas les déduire du nom de la catégorie.
- La coquille du nom de la scène de ferme a été corrigée sur `main` ; le registre utilise désormais `animaux_ferme_scene.png`. Le nom de `animaux_forêt_couverture.png` contient un accent Unicode décomposé, contrairement aux noms `foret` des scènes. Utiliser les chemins réels, sans normalisation implicite. Aucun fichier n’a été renommé.
- Certaines références présentent des détails à arbitrer par rapport aux interdictions de textures, hachures et ombrages de la charte : intérieur hachuré de la niche du chiot, textures et zone sombre dans la scène de ferme, nuances visibles sur le nez du blaireau. Ce sont des points d’attention, pas des références approuvées ni une autorisation de reproduire ces écarts.
- Les illustrations de couvertures sont sans titre ni marque : les modèles Canva approuvés restent nécessaires pour contrôler la typographie et la mise en page complète.
- La charte conserve la mention « à valider » malgré sa validation exprimée dans la conversation. Une mise à jour de son statut et une trace durable des validations individuelles seraient à proposer séparément, avec accord de l’utilisateur.
- Les instructions de l’orchestrateur ne nomment pas encore le README ou le registre ; les trois sous-agents les consultent désormais explicitement et attendent les références applicables dans leur mission. Un renvoi dans AGENTS.md reste une amélioration séparée non appliquée ici.

L’audit initial n’a modifié aucune image. La finalisation documentaire du 14 novembre 2026 ajoute les trois catégories à la charte et les renvois au README et au registre dans les trois configurations de sous-agents. Elle ne modifie ni les images ni les statuts du registre. `audit-proposals.md` reste le document historique des propositions : les propositions d’orientation et de résolution n’ont pas été appliquées.
