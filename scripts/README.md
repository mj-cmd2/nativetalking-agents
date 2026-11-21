# Vérification technique des images

Depuis la racine du dépôt, avec Python 3 et Pillow (`python3 -m pip install Pillow` si nécessaire) :

```sh
python3 scripts/verify_image.py assets/validated/solo/marmotte_solo_v1.png --expected-format PNG --expected-ratio 1:1
```

Le script vérifie l’intégrité et le décodage complet, puis retourne sur stdout un objet JSON : `status`, `file`, `format`, `width_px`, `height_px`, `sha256`. Les options vérifient le format réel et le ratio exact ; sans elles, ces contraintes ne sont pas imposées. L’extension du nom n’est pas utilisée pour deviner le format.

Code de sortie : **0** si les contrôles réussissent, **1** pour fichier absent, corrompu ou non conforme, **2** pour une commande invalide. Les erreurs de vérification sont renvoyées dans `errors`. Le script n’écrit aucun fichier et ne modifie ni pixels ni métadonnées. Il ne réalise pas de QA artistique, ne confirme aucune validation humaine et ne certifie pas l’aptitude à l’impression.

L’illustrateur reprend les résultats dans sa trace existante sans l’écraser par une redirection du seul résultat technique. Les paramètres de génération et le prompt proviennent de l’appel réel, pas de ce script.

Vérifications de l’utilitaire :

```sh
python3 -m unittest discover -s scripts/tests -v
```
