# Data dictionary | Dictionnaire de données

## English
| Field | Meaning | Validation |
| --- | --- | --- |
| weight | Relative contribution of risk dimension | Finite, non-negative; total 1 |
| inherent_likelihood | Analyst rating before controls | Integer 1 to 5 |
| impact | Severity if risk materialises | Integer 1 to 5 |
| control_effectiveness | Evidenced reduction from relevant controls | 0 to 1 |
| evidence_confidence | Confidence in supporting evidence | 0 to 1 |
| velocity | Expected speed of materialisation | Integer 1 to 5 |
| reversibility | Ability to reverse or recover | Integer 1 to 5 |
| observed_value | Recorded indicator value | Numeric, declared unit |
| warning_threshold | First escalation threshold | Ordered by indicator direction |
| critical_threshold | Critical escalation threshold | Ordered by indicator direction |
| observed_on | Observation date | ISO date, not after cut-off |
| source_reference | Traceable source identifier | Required |
| exposure_link | Affected activity or asset | Required and specific |

## Français
| Champ | Signification | Validation |
| --- | --- | --- |
| weight | Contribution relative d'une dimension | Finie, positive ou nulle ; total égal à 1 |
| inherent_likelihood | Note avant contrôles | Entier de 1 à 5 |
| impact | Gravité en cas de matérialisation | Entier de 1 à 5 |
| control_effectiveness | Réduction documentée par les contrôles pertinents | De 0 à 1 |
| evidence_confidence | Confiance dans les preuves | De 0 à 1 |
| velocity | Vitesse attendue de matérialisation | Entier de 1 à 5 |
| reversibility | Capacité à inverser ou réparer l'impact | Entier de 1 à 5 |
| observed_value | Valeur enregistrée de l'indicateur | Valeur numérique et unité déclarée |
| warning_threshold | Premier seuil d'escalade | Ordre selon le sens de l'indicateur |
| critical_threshold | Seuil critique | Ordre selon le sens de l'indicateur |
| observed_on | Date d'observation | Date ISO, au plus égale à la date de référence |
| source_reference | Identifiant de source traçable | Obligatoire |
| exposure_link | Activité ou actif concerné | Obligatoire et précis |
