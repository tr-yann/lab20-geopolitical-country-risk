"""Run the synthetic Lab 20 country-risk case and print an auditable summary."""
import json
from country_risk import RiskDimension, Scenario, assess_country_risk, validate_scenarios
from early_warning import Indicator, assess_indicators

dimensions = [
    RiskDimension("political_and_institutional", .20, 3, 5, .25, .75, 4, 4),
    RiskDimension("macroeconomic_and_currency", .15, 4, 4, .30, .85, 4, 3),
    RiskDimension("regulatory_and_legal", .15, 3, 4, .35, .70, 3, 3),
    RiskDimension("security_and_continuity", .15, 2, 5, .40, .65, 3, 4),
    RiskDimension("supply_chain_and_infrastructure", .15, 3, 4, .30, .70, 4, 3),
    RiskDimension("digital_and_data_sovereignty", .10, 3, 3, .35, .60, 3, 3),
    RiskDimension("climate_and_environment", .10, 2, 4, .40, .55, 2, 3),
]
risk = assess_country_risk(dimensions)
scenarios = validate_scenarios([
    Scenario("Baseline", 12, ("Policy continuity", "Stable logistics"),
             ("Budget execution", "Port dwell time"), ("Normal operating cost",),
             ("Proceed with monitoring",), .65),
    Scenario("Adverse", 12, ("Currency pressure", "Regulatory delays"),
             ("FX depreciation", "Permit backlog"), ("Higher working capital", "Delayed commissioning"),
             ("Stage capital", "Add supplier alternatives"), .55),
    Scenario("Severe", 6, ("Security deterioration", "Trade route disruption"),
             ("Security incidents", "Port closure"), ("Temporary suspension", "Supply interruption"),
             ("Pause new commitments", "Activate continuity plan", "Review exit triggers"), .40),
])
alerts = assess_indicators([
    Indicator("FX-01", "Annual currency depreciation", "percent", 18, 10, 20,
              "HIGHER_IS_WORSE", "2026-06-15", "SYNTH-FX-01", "Country analyst", .75,
              "Imported equipment and repatriation"),
    Indicator("LOG-01", "Port dwell time", "days", 8, 7, 12,
              "HIGHER_IS_WORSE", "2026-06-20", "SYNTH-LOG-01", "Supply chain lead", .8,
              "Critical imported spares"),
], "2026-06-30", max_age_days=90)
print(json.dumps({
    "case": "SAMPLE-COUNTRY-001",
    "notice": "Synthetic training scenario. Not an actual country assessment.",
    "risk_assessment": risk,
    "scenarios": scenarios,
    "early_warning": alerts,
    "decision_boundary": "No entry, investment, sanctions or legal decision is automated.",
}, indent=2))
