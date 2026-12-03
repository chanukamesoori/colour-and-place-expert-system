"""Local export of actual inference data and provenance."""
import html
import json
import hashlib
from .data import ROOT,read

def report_json(result):
    payload={**result,'rule_map':read('executable_rule_map.json'),'source_index':read('source_index.json'),'source_records':read('source_rule_registry.json'),'knowledge_hashes':{name:hashlib.sha256((ROOT/'knowledge'/name).read_bytes()).hexdigest() for name in ['master_rules.json','conflict_policies.json','palette_library.json','prototype_parameters.json']}}
    return json.dumps(payload,indent=2,ensure_ascii=False)

def report_html(result):
    content=html.escape(report_json(result))
    return '<!doctype html><html lang="en"><meta charset="utf-8"><title>Interior colour consultation</title><body><h1>Interior colour consultation</h1><p>Conceptual proposals; not professional validation or compliance.</p><pre style="white-space:pre-wrap">'+content+'</pre></body></html>'
