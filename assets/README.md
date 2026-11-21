# Assets NativeTalking

## Organisation

- `work/<carnet>/<phase>/<sujet>/` : travaux, traces et rapports ; voir [work/README.md](work/README.md).
- `validated/{solo,en-contexte,scene}/` : images approuvées mutualisées, sans sous-dossier par sujet.
- `validated/by-carnet/<carnet>/` : couvertures et fiches produit propres au carnet.
- [../production/](../production/) : suivi des carnets, avec les identifiants des assets utilisés.

## Registre

[validated/manifest.json](validated/manifest.json) contient une liste `assets` :

| Champ | Contenu |
| --- | --- |
| `id` | Identifiant unique et stable. |
| `fr`, `en` | Mot français et traduction anglaise. |
| `type` | `solo`, `en-contexte`, `scene`, `couverture` ou `fiche-produit`. |
| `file` | Chemin depuis la racine du dépôt, avec nom versionné. |
| `sha256` | Empreinte du fichier exact approuvé. |
| `restrictions` | Liste facultative de limites ou exceptions propres à l’asset. |

Seul l’orchestrateur inscrit un fichier présent après validation humaine explicite, selon [AGENTS.md](../AGENTS.md). L’entrée indique cette approbation ; aucun champ de preuve supplémentaire n’est requis. Lire uniquement les entrées utiles.

## Archivage

Vérifier l’identité et l’approbation du fichier, calculer SHA-256, conserver les octets et inscrire l’entrée. Ne jamais écraser une version approuvée ni dupliquer un asset par carnet.

Noms sans espaces ni accents, par exemple `marmotte_solo_v1.png` ou `marmotte_montagne_contexte_v4.png`. La version désigne le fichier approuvé, sans supposer un historique de génération externe.
