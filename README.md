[English](#english-version) | [Français](#version-française)

<a id="english-version"></a>

# Lab 20: Geopolitical Risk, Country Intelligence and International Investment Strategy

Advanced bilingual laboratory for country intelligence, geopolitical and institutional risk, international market entry, investment exposure, scenario planning and early-warning governance.

## Senior-level scope
- Political stability, institutional capacity, governance and policy continuity.
- Macroeconomic, sovereign, currency, fiscal and financial conditions.
- Regulatory change, sanctions, export controls and foreign investment restrictions.
- Security, conflict exposure, infrastructure and business continuity.
- Trade routes, logistics, energy, critical inputs and supply-chain concentration.
- Labour market, skills, industrial relations and social conditions.
- Climate, water, environment and physical asset exposure.
- Cyber security, data sovereignty, digital infrastructure and cross-border data rules.
- Evidence provenance, source reliability, freshness, confidence and contradiction handling.
- Inherent and residual risk, evidence coverage and exposure-specific assessment.
- Baseline, adverse and severe scenarios with triggers and response options.
- Early-warning thresholds, ownership, escalation, review cadence and closure evidence.
- Market-entry options, investment staging, exposure limits and exit readiness.

## Repository map
- `country_risk.py`: weighted inherent and residual risk with evidence coverage.
- `early_warning.py`: indicator register, threshold evaluation and escalation.
- `test_*.py`: automated unit and boundary tests.
- `data/sample_country.json`: synthetic country profile only.
- `docs/`: bilingual methodology, data dictionary, governance and advanced specification.
- `.github/workflows/quality.yml`: automated tests and content checks.

## Run
Python 3.11 or later. No runtime third-party dependencies.
```bash
python -m unittest discover -v
python early_warning.py
python run_sample.py
```

## Analytical discipline
Country scores structure analyst judgement. They are not calibrated probabilities, forecasts or a substitute for site, counterparty and project assessment. Evidence coverage is separate from risk. Low coverage means the result is provisional. Sanctions and export-control exposure must be checked against current authoritative sources by qualified reviewers.

Scenarios are alternative narratives, not probability-weighted predictions. No country score alone authorises entry, investment, withdrawal or an operational decision. Decisions must reflect the organisation's actual footprint, counterparties, contractual exposure, risk appetite, legal duties and ability to mitigate or exit.

All case data is synthetic. The laboratory does not provide intelligence collection, legal opinions, sanctions clearance, security guarantees or investment approval.

## Pathways
International strategy; country and political risk; enterprise risk; industrial and infrastructure investment; institutional analysis; consulting; international management research; enterprise development.

## Worked case and language
See the [bilingual worked case study](docs/CASE_STUDY.en-fr.md) and [README.fr.md](README.md#version-française). Methodology, data dictionary, governance and specification contain substantive English and French material.

MIT License.

---

<a id="version-française"></a>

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
Voir l'[étude de cas bilingue](docs/CASE_STUDY.en-fr.md) et le [README anglais](README.md#english-version). La méthodologie, le dictionnaire, la gouvernance et la spécification comportent un contenu substantiel en français et en anglais.

Licence MIT.
