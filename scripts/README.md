# Vérification technique des images

Depuis la racine du dépôt, avec Python 3 et Pillow :

```sh
python3 -m pip install Pillow
python3 scripts/verify_image.py assets/validated/solo/marmotte_solo_v1.png --expected-format PNG --expected-ratio 1:1
```

Installer Pillow uniquement si nécessaire. Les options contrôlent le format réel et le ratio exact ; sans elles, ces contraintes ne sont pas imposées.

Sortie JSON : `status`, `file` et, lorsque le décodage réussit, `format`, `width_px`, `height_px`, `sha256` ; `errors` en cas d’échec.

Codes de sortie : `0` réussite, `1` erreur de fichier, de dépendance ou de conformité, `2` commande invalide.

L’utilitaire lit le fichier sans modifier ses pixels ou métadonnées. Il ne réalise ni QA artistique ni certification d’impression. Intégrer son résultat à la trace sans écraser les autres informations.

## Tests de l’utilitaire

À exécuter lors d’une modification du script, pas pour chaque illustration :

```sh
python3 -m unittest discover -s scripts/tests -v
```
