"""Typed, finite input boundary. No executable rule text from user input."""
from dataclasses import dataclass, asdict
import math
from .data import read
from .colour_math import validate_hex
CATALOG = {q["id"]: q for q in read("question_catalog.json")}
STATUSES = {"known", "unknown", "skipped", "assumed", "not_applicable"}
PROVENANCE = set(read("fact_contract.json")["provenance"])
EVIDENCE_KEYS = {"slip_suitability", "moisture_suitability", "boundary_visibility", "finish_washability", "local_safety_status", "acoustic_suitability", "measured_lrv", "life_cycle_cost", "lightfastness_status", "visual_review", "floor_wear_suitability"}

@dataclass(frozen=True)
class Answer:
    key: str
    value: object = "unknown"
    status: str = "known"
    provenance: str = "user"
    reference: str = ""
    evidence_state: str = ""

    def validated(self):
        if self.key not in CATALOG: raise ValueError(f"Unsupported input: {self.key}")
        if self.status not in STATUSES or self.provenance not in PROVENANCE: raise ValueError("Invalid state or provenance")
        if self.evidence_state not in {"", "documented", "pending", "unknown", "not_applicable", "reported_failure"}: raise ValueError("Invalid evidence state")
        if self.evidence_state in {"pending","unknown"} and self.status != "unknown": raise ValueError("Pending evidence must remain unknown")
        if self.evidence_state == "not_applicable" and self.status != "not_applicable": raise ValueError("Keep not-applicable evidence explicit")
        if not isinstance(self.reference,str): raise ValueError("Evidence reference must be text")
        if len(self.reference)>2000: raise ValueError("Evidence reference is too long")
        if self.evidence_state == "documented" and (self.status != "known" or self.provenance not in {"manufacturer","measured"} or not self.reference.strip()): raise ValueError("Documented evidence requires a known finding, provenance and reference")
        if self.evidence_state == "reported_failure" and (self.status != "known" or self.value != "unsuitable"): raise ValueError("Reported failure requires an unsuitable finding")
        if self.status == "assumed": raise ValueError("Assumptions are not collected by this prototype; use explicit user answers.")
        if self.status != "known": return Answer(self.key,"unknown",self.status,self.provenance,self.reference,self.evidence_state)
        q=CATALOG[self.key];value=self.value
        if q["type"] == "enum" and value not in q["options"]: raise ValueError(f"Choose an allowed value for {self.key}")
        if q["type"] == "number":
            if isinstance(value,bool): raise ValueError("A number is required")
            try: value=float(value)
            except (TypeError,ValueError): raise ValueError("A number is required") from None
            if not math.isfinite(value) or not q['min']<=value<=q['max']: raise ValueError(f"Use a finite number between {q['min']} and {q['max']}")
        if q["type"] == "hex": value=validate_hex(value)
        if self.key in EVIDENCE_KEYS and (value == "verified_suitable" or q['type']=='number'):
            if self.provenance not in {"measured","manufacturer"} or not self.reference.strip():
                raise ValueError("Record measured/manufacturer provenance and an evidence reference; otherwise leave unknown.")
        return Answer(self.key,value,self.status,self.provenance,self.reference,self.evidence_state)

    def to_dict(self): return asdict(self)
