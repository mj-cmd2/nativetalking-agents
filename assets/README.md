# Bibliothèque de production NativeTalking

`validated/manifest.json` indexe uniquement les fichiers finaux explicitement approuvés et réellement présents. `asset_fields` décrit le contrat de chaque entrée ; `assets` est vide à l’initialisation. Aucun modèle fictif n’est enregistré comme illustration. Les `.gitkeep` sont uniquement des marqueurs de dossiers.

- `validated/solo/`, `validated/en-contexte/`, `validated/scene/` : fichiers communs réutilisables entre carnets.
- `validated/by-carnet/animaux-montagne/couverture/` et `fiche-produit/` : ressources finales propres à ce carnet.
- `animaux-montagne/production.json` et `PLAN.md` : préparation et suivi hors bibliothèque approuvée. Les futurs essais seront conservés dans un répertoire de travail extérieur à `validated/`.

## Recherche et archivage

Suivre la procédure d’AGENTS.md : bibliothèque du projet, puis Canva si aucun solo approuvé n’est disponible, puis création seulement après absence confirmée. Une recherche Canva bloquée ne vaut pas absence. Les imports Canva passent par un téléchargement et un upload manuels de l’utilisateur ; aucune récupération automatique n’est supposée.

Avant archivage : ouvrir le fichier, vérifier son identité et son approbation humaine pour cette version exacte, calculer SHA-256, conserver ses octets, puis renseigner tous les champs définis dans le manifeste. Date exacte inconnue : null. Une version ne découle pas du seul nom du fichier ; v1 désigne la première version effectivement approuvée enregistrée pour cet asset, pas une génération Canva supposée.

Nommer sans espaces ni accents : `marmotte_solo_v1.png`, `marmotte_montagne_contexte_v1.png`, `animaux_montagne_scene_v1.png`. Préserver chaque version approuvée et référencer le même fichier central dans les carnets concernés ; aucune duplication par carnet. Une empreinte ou preuve absente interdit l’inscription dans `assets`.

Les modèles de `references/` restent séparés : validation comme référence artistique, approbation d’une illustration finale et autorisation d’intégration Canva sont trois décisions distinctes. L’archivage n’autorise ni publication GitHub ni modification Canva.

## Marmotte attendue

Emplacement réservé : `validated/solo/marmotte_solo_v1.png` (aucun fichier image créé). La marmotte est signalée approuvée par l’utilisateur ; la provenance rapportée est le design Canva DAHaLbY9tQ0, page 2, média MAHaLny0gFY. Le visuel est visible dans le chat, mais aucun fichier image exploitable ni identifiant de téléchargement n’a été exposé à cette session. Pas d’entrée au manifeste avant réception des octets et confirmation de leur correspondance avec la version approuvée. Ne pas régénérer cette marmotte.
