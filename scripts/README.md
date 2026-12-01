# Vérification technique des images

Depuis la racine du dépôt, avec Python 3 et Pillow :

```sh
python3 -m pip install Pillow
python3 scripts/verify_image.py assets/validated/solo/marmotte_solo_v1.png --expected-format PNG --type solo --style-check
```

Installer Pillow uniquement si nécessaire. Sans option, seul le décodage est vérifié.

## Options

| Option | Effet |
| --- | --- |
| `--expected-format PNG` | Format réel attendu (l'extension ne compte pas). |
| `--type solo\|en-contexte\|scene` | Impose le ratio de la charte : solo 1:1, en-contexte 4:3. Pour `scene`, aucun ratio imposé. |
| `--expected-ratio 4:3` | Ratio exact ; remplace celui du type. |
| `--min-size N` | Plus petit côté minimal en pixels (valeur donnée par le brief). |
| `--style-check` | Contrôle des illustrations intérieures : couleur, aplats gris, fond, épaisseur de trait. Ne pas l'utiliser sur une couverture (couleur). |
| `--stroke-range MIN:MAX` | Avertit si l'épaisseur de trait estimée sort de cette plage, en pixels (avec `--style-check`). |

## Résultat

Sortie JSON : `status`, `file` et, lorsque le décodage réussit, `format`, `width_px`, `height_px`, `sha256` ; `metrics` avec `--style-check` ; `errors` et `warnings` si nécessaire.

| `status` | Sens | Code de sortie |
| --- | --- | --- |
| `OK` | Aucun écart détecté. | `0` |
| `WARN` | Point à examiner sur l'image (non bloquant). | `0` |
| `ERROR` | Fichier illisible, format ou ratio faux, taille insuffisante ou couleur détectée. | `1` |

Commande invalide : code `2`.

## Ce que `--style-check` détecte

- **Couleur** (erreur) : plus de 0,05 % de pixels colorés.
- **Aplats gris** (avertissement) : zones grises de plus de 0,01 % de l'image, hors contours lissés. Une exception validée (gris du nez du blaireau) peut le déclencher : c'est au reviewer de trancher.
- **Fond non uniforme** (avertissement) : plus de 0,1 % de zones quasi blanches.
- **Épaisseur de trait** : estimation en pixels dans `metrics.stroke_px`, sans seuil par défaut ; elle ne sert qu'à comparer des images entre elles ou avec `--stroke-range`.
- Transparence et fichier PNG sans extension `.png` : avertissements.

Seuils calibrés sur les illustrations validées du dépôt ; ils sont définis en tête de `verify_image.py`. L'utilitaire lit le fichier sans modifier ses pixels ou métadonnées. Il ne réalise ni QA artistique ni certification d'impression. Intégrer son résultat à la trace sans écraser les autres informations.

## Tests de l'utilitaire

À exécuter lors d'une modification du script, pas pour chaque illustration :

```sh
python3 -m unittest discover -s scripts/tests -v
```

## Recadrage Canva

Pour une illustration en contexte du carnet Noël :

```sh
python3 scripts/verify_image.py image.png --expected-format PNG --type en-contexte --canva-model noel --crop-preview image-cadre.png
```

Le cadre de Noël est défini dans `references/cadres-canva.json`. Pour un autre cadre, utiliser `--canva-frame LARGEUR:HAUTEUR`. Le script reproduit le remplissage centré sans étirement. Il indique le rectangle visible en pixels source et compte les pixels sombres (luminance inférieure à 128, sur fond blanc) hors du cadre. Un trait coupé renvoie `ERROR`. L’aperçu facultatif est écrit dans un nouveau fichier PNG, y compris si des traits sont coupés.
