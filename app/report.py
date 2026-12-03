"""Local export of actual inference data and provenance."""
import html
import json
import hashlib
from .data import ROOT,read

def report_json(result):
    bundle=result.get('provenance_bundle') or {name:read(name) for name in ('executable_rule_map.json','source_index.json','source_rule_registry.json')}
    payload={**result,'rule_map':bundle['executable_rule_map.json'],'source_index':bundle['source_index.json'],'source_records':bundle['source_rule_registry.json']}
    return json.dumps(payload,indent=2,ensure_ascii=False)

def report_html(result):
    content=html.escape(report_json(result))
    return '<!doctype html><html lang="en"><meta charset="utf-8"><title>Interior colour consultation</title><body><h1>Interior colour consultation</h1><p>Conceptual proposals; not professional validation or compliance.</p><pre style="white-space:pre-wrap">'+content+'</pre></body></html>'
