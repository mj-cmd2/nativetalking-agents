# Travaux en cours

Depuis la racine du dépôt :

```text
assets/work/<carnet>/<phase>/<sujet>/
├── <sujet>_<phase>_vN.png
├── <sujet>_<phase>_vN.trace.json
└── <sujet>_<phase>_vN.qa.json
```

- Phases : `solo`, `en-contexte`, `scene` ; identifiants sans espaces ni accents.
- L’orchestrateur attribue le dossier exact (`output_dir`) et conserve le rapport QA dans `.qa.json`.
- L’illustrateur enregistre l’image et la trace selon son [contrat](../../.codex/agents/illustrator.toml).
- Chaque nouvelle version utilise un nom distinct. Les anciens essais peuvent conserver leur emplacement historique.

La présence ici n’indique aucune approbation. Après validation humaine, l’orchestrateur archive le fichier exact selon [assets/README.md](../README.md). Les traces et rapports restent dans le dossier de travail.
