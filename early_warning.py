"""Deterministic early-warning indicator monitoring and escalation."""
from dataclasses import dataclass
from datetime import date
from math import isfinite
from typing import Sequence

class IndicatorInputError(ValueError):
    pass

@dataclass(frozen=True)
class Indicator:
    indicator_id: str
    name: str
    unit: str
    observed_value: float
    warning_threshold: float
    critical_threshold: float
    direction: str
    observed_on: str
    source_reference: str
    owner: str
    confidence: float
    exposure_link: str

def assess_indicators(items: Sequence[Indicator], as_of: str, max_age_days: int = 90) -> dict:
    try: cutoff=date.fromisoformat(as_of)
    except ValueError as exc: raise IndicatorInputError("as_of must be an ISO date") from exc
    if max_age_days<0: raise IndicatorInputError("max_age_days must be non-negative")
    ids=[x.indicator_id.strip() for x in items]
    if any(not x for x in ids) or len(ids)!=len(set(ids)):
        raise IndicatorInputError("indicator identifiers must be present and unique")
    rows=[]; escalations=[]
    for x in items:
        if x.direction not in {"HIGHER_IS_WORSE","LOWER_IS_WORSE"}:
            raise IndicatorInputError("unsupported threshold direction")
        if not all(isfinite(value) for value in (x.observed_value,x.warning_threshold,x.critical_threshold,x.confidence)):
            raise IndicatorInputError("observations, thresholds and confidence must be finite")
        if not 0<=x.confidence<=1: raise IndicatorInputError("confidence must be between 0 and 1")
        if x.warning_threshold==x.critical_threshold: raise IndicatorInputError("thresholds must differ")
        if not all(value.strip() for value in (x.name,x.unit,x.source_reference,x.owner,x.exposure_link)):
            raise IndicatorInputError("name, unit, source, owner and exposure link are required")
        try: observed=date.fromisoformat(x.observed_on)
        except ValueError as exc: raise IndicatorInputError("observed_on must be an ISO date") from exc
        if observed>cutoff: raise IndicatorInputError("observation date cannot be after assessment cut-off")
        age=(cutoff-observed).days; stale=age>max_age_days
        if x.direction=="HIGHER_IS_WORSE":
            if x.warning_threshold>=x.critical_threshold: raise IndicatorInputError("warning must be below critical")
            level="CRITICAL" if x.observed_value>=x.critical_threshold else "WARNING" if x.observed_value>=x.warning_threshold else "NORMAL"
        else:
            if x.warning_threshold<=x.critical_threshold: raise IndicatorInputError("warning must be above critical")
            level="CRITICAL" if x.observed_value<=x.critical_threshold else "WARNING" if x.observed_value<=x.warning_threshold else "NORMAL"
        if stale:
            level="STALE_CRITICAL" if level=="CRITICAL" else "STALE_WARNING" if level=="WARNING" else "DATA_STALE"
        if level in {"WARNING","CRITICAL","STALE_WARNING","STALE_CRITICAL","DATA_STALE"}:
            escalations.append(x.indicator_id)
        rows.append({"indicator_id":x.indicator_id,"name":x.name,"value":x.observed_value,"unit":x.unit,
                     "level":level,"age_days":age,"stale":stale,"confidence_pct":round(x.confidence*100,1),
                     "owner":x.owner,"exposure_link":x.exposure_link,"source_reference":x.source_reference})
    return {"assessment_cutoff":as_of,"indicators":rows,"escalation_ids":escalations,
            "decision_rule":"Stale observations are escalated even when recorded values appear normal.",
            "limitations":["Thresholds require documented calibration and local context.",
                           "An alert prompts analyst review; it is not proof of causation or a prediction."]}

if __name__=="__main__":
    sample=[Indicator("FX-01","Annual currency depreciation","percent",18,10,20,"HIGHER_IS_WORSE",
                      "2026-05-01","SAMPLE-SOURCE-01","Country analyst",.7,"Import costs and repatriation")]
    print(assess_indicators(sample,"2026-06-30"))
