# Bibliothèque de production NativeTalking

## Organisation

- `validated/solo/`, `validated/en-contexte/`, `validated/scene/` : images approuvées, mutualisées entre carnets, sans sous-dossier par sujet.
- `validated/by-carnet/<carnet>/` : couvertures et fiches produit propres au carnet.
- `work/` : essais, traces et rapports QA ; voir `work/README.md`.
- `../production/<carnet>.json` : suivi du carnet et identifiants des assets utilisés.

## Registre minimal

`validated/manifest.json` contient uniquement une liste `assets` de fichiers réellement présents et humainement approuvés. Seul l’orchestrateur ajoute une entrée après validation explicite de la version exacte. Aucun champ de preuve ou de statut de validation n’est nécessaire ; la présence dans le registre indique cette approbation.

Chaque entrée contient :
- `id` : identifiant unique et stable, utilisé dans le suivi ;
- `fr`, `en` : mot français et traduction anglaise ;
- `type` : `solo`, `en-contexte`, `scene`, `couverture` ou `fiche-produit` ;
- `file` : chemin depuis la racine du dépôt, avec nom versionné ;
- `sha256` : empreinte des octets approuvés ;
- `restrictions` : liste facultative de limites ou exceptions propres à l’asset.

Les carnets associés sont déterminés par le suivi de production. Lire uniquement les entrées utiles à la mission.

## Archivage et réutilisation

Appliquer `AGENTS.md`. Avant archivage, vérifier l’identité du fichier et sa validation humaine explicite, calculer SHA-256, puis conserver ses octets et inscrire l’entrée. Une simple présence dans un dossier ne suffit pas. Ne jamais écraser une version approuvée.

Nommer sans espaces ni accents : `marmotte_solo_v1.png`, `marmotte_montagne_contexte_v4.png`. La version identifie le fichier exact approuvé, sans supposer un historique de génération externe. Réutiliser le fichier central sans doublon par carnet ; vérifier son empreinte et ses restrictions.

Les références artistiques restent distinctes des productions approuvées. L’archivage n’autorise ni publication GitHub ni modification Canva.
