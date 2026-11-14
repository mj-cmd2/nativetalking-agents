# Bibliothèque de production NativeTalking

`validated/manifest.json` indexe uniquement les fichiers finaux explicitement approuvés et réellement présents. `asset_fields` décrit le contrat de chaque entrée ; `assets` est vide à l’initialisation. Aucun modèle fictif n’est enregistré comme illustration. Les `.gitkeep` sont uniquement des marqueurs de dossiers.

- `validated/solo/`, `validated/en-contexte/`, `validated/scene/` : fichiers communs réutilisables entre carnets.
- `validated/by-carnet/animaux-montagne/couverture/` et `fiche-produit/` : ressources finales propres à ce carnet.
- `animaux-montagne/production.json` et `PLAN.md` : préparation et suivi hors bibliothèque approuvée. Les futurs essais seront conservés dans un répertoire de travail extérieur à `validated/`.

## Recherche et archivage

Suivre la procédure d’AGENTS.md : vérifier les assets du projet et réutiliser le solo approuvé présent. L’utilisateur gère la recherche externe et les uploads. Un mot réservé à un upload reste bloqué ; les autres absents peuvent être générés dans le périmètre explicitement autorisé, sans recherche Canva obligatoire. Revérifier le registre avant chaque lancement. L’absence d’accès Canva ne prouve pas l’absence d’existant externe ; aucune récupération automatique n’est supposée.

Avant archivage : ouvrir le fichier, vérifier son identité et son approbation humaine pour cette version exacte, calculer SHA-256, conserver ses octets, puis renseigner tous les champs définis dans le manifeste. Date exacte inconnue : null. Une version ne découle pas du seul nom du fichier ; v1 désigne la première version effectivement approuvée enregistrée pour cet asset, pas une génération Canva supposée.

Nommer sans espaces ni accents : `marmotte_solo_v1.png`, `marmotte_montagne_contexte_v1.png`, `animaux_montagne_scene_v1.png`. Préserver chaque version approuvée et référencer le même fichier central dans les carnets concernés ; aucune duplication par carnet. Une empreinte ou preuve absente interdit l’inscription dans `assets`.

Les modèles de `references/` restent séparés : validation comme référence artistique, approbation d’une illustration finale et autorisation d’intégration Canva sont trois décisions distinctes. L’archivage n’autorise ni publication GitHub ni modification Canva.

## Marmotte enregistrée

`validated/solo/marmotte_solo_v1.png` est présent dans Git (ajout utilisateur au commit `b3c14a7`), ouvert et vérifié visuellement. Son entrée `asset-marmotte-solo-v1` documente la validation humaine, l’empreinte et la provenance rapportée : design Canva DAHaLbY9tQ0, page 2, média MAHaLny0gFY. Aucun téléchargement automatique n’a été effectué.

Le fichier porte le nom versionné marmotte_solo_v1.png ; ses octets et son empreinte restent inchangés. La version approuvée v1 est enregistrée dans le manifeste. Le solo est disponible comme source prioritaire pour une future illustration en contexte, sans autorisation de génération ni validation implicite de cette future image.
