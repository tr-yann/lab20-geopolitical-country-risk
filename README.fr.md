# Laboratoire 20 : Risque géopolitique, intelligence pays et stratégie d'investissement international

Laboratoire bilingue de niveau avancé consacré à l'intelligence pays, aux risques géopolitiques et institutionnels, à l'entrée sur les marchés internationaux, à l'exposition des investissements, aux scénarios et à la gouvernance de l'alerte précoce.

## Périmètre de niveau senior
- Stabilité politique, capacité institutionnelle, gouvernance et continuité des politiques publiques.
- Conditions macroéconomiques, souveraines, monétaires, budgétaires et financières.
- Évolutions réglementaires, sanctions, contrôles à l'exportation et restrictions aux investissements étrangers.
- Sécurité, exposition aux conflits, infrastructures et continuité d'activité.
- Routes commerciales, logistique, énergie, intrants critiques et concentration des approvisionnements.
- Marché du travail, compétences, relations sociales et conditions de travail.
- Climat, eau, environnement et exposition des actifs physiques.
- Cybersécurité, souveraineté des données, infrastructures numériques et règles de transfert transfrontalier.
- Provenance des preuves, fiabilité des sources, fraîcheur, confiance et traitement des contradictions.
- Risques inhérents et résiduels, couverture des preuves et analyse selon l'exposition réelle.
- Scénarios central, défavorable et sévère avec déclencheurs et options de réponse.
- Seuils d'alerte, responsables, escalade, fréquence de revue et preuves de clôture.
- Options d'entrée sur le marché, phasage des investissements, limites d'exposition et préparation de sortie.

## Organisation
- `country_risk.py` : risques inhérents et résiduels pondérés et couverture des preuves.
- `early_warning.py` : registre d'indicateurs, seuils et escalade.
- `test_*.py` : tests unitaires et tests de limites.
- `data/sample_country.json` : profil pays synthétique uniquement.
- `docs/` : méthodologie, dictionnaire, gouvernance et spécification bilingues.
- `.github/workflows/quality.yml` : tests automatisés et contrôles de contenu.

## Exécution
Python 3.11 ou supérieur. Aucune dépendance tierce à l'exécution.
```bash
python -m unittest discover -v
python early_warning.py
python run_sample.py
```

## Discipline d'analyse
Les scores pays structurent le jugement de l'analyste. Ils ne constituent ni des probabilités calibrées, ni des prévisions, ni un substitut à l'analyse du site, de la contrepartie et du projet. La couverture des preuves est distincte du niveau de risque. Une couverture faible rend le résultat provisoire. Les sanctions et contrôles à l'exportation doivent être vérifiés dans des sources officielles à jour par des personnes qualifiées.

Les scénarios sont des récits alternatifs, et non des prévisions pondérées par probabilité. Aucun score pays ne suffit à autoriser une entrée, un investissement, un retrait ou une décision opérationnelle. La décision doit refléter l'empreinte réelle de l'organisation, ses contreparties, ses engagements contractuels, son appétence au risque, ses obligations légales et sa capacité à réduire le risque ou à sortir.

Toutes les données de cas sont synthétiques. Le laboratoire ne réalise pas de collecte de renseignement et ne fournit ni avis juridique, ni validation des sanctions, ni garantie de sécurité, ni approbation d'investissement.

## Parcours
Stratégie internationale ; risque pays et politique ; gestion des risques d'entreprise ; investissements industriels et d'infrastructures ; analyse institutionnelle ; conseil ; recherche en management international ; développement d'entreprise.

## Étude de cas et langues
Voir l'[étude de cas bilingue](docs/CASE_STUDY.en-fr.md) et le [README anglais](README.md). La méthodologie, le dictionnaire, la gouvernance et la spécification comportent un contenu substantiel en français et en anglais.

Licence MIT.