# Fichiers de travail NativeTalking

Emplacement des nouvelles productions non approuvées, depuis la racine du dépôt :

```text
assets/work/<carnet>/<phase>/<sujet>/
├── <sujet>_<phase>_vN.png
├── <sujet>_<phase>_vN.trace.json
└── <sujet>_<phase>_vN.qa.json
```

Phases : `solo`, `en-contexte`, `scene`. Utiliser des identifiants de carnet et de sujet sans espaces ni accents. L’orchestrateur fournit un `output_dir` exact par sujet et des versions distinctes ; aucun sous-agent ne choisit un autre dossier ou n’écrase une version existante. Une correction peut repartir d’une ancienne version, sans remettre le compteur à zéro.

- L’illustrateur écrit les PNG et traces dans son périmètre. Chaque trace conserve le prompt exact, les sources et versions, les paramètres disponibles, le compteur de corrections et le résultat de `scripts/verify_image.py`.
- Le reviewer indépendant fournit son résultat QA ; l’orchestrateur le conserve dans le fichier `.qa.json` si le reviewer est en lecture seule.
- Les retours des agents restent courts ; les détails sont conservés dans les traces et rapports. Les registres et le suivi restent gérés par l’orchestrateur.

Pour le carnet montagne, les trois dossiers de phase sont préparés. Les dossiers par sujet existent déjà pour les solos ; les autres sont créés à réception d’une mission autorisée. Les anciens essais dans `animaux-montagne/marmotte/` restent en place : aucun déplacement ni renommage n’est effectué par cette mise en place.

Aucun fichier ici n’est approuvé du seul fait de sa présence. Seule l’approbation humaine d’une version exacte permet à l’orchestrateur de l’archiver sans altération dans la bibliothèque commune `assets/validated/` et d’enregistrer sa preuve et son empreinte.
