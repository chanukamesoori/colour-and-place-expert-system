"""Integrity checks for supplied build-kit data, not a test of inference."""
import json
from pathlib import Path
from collections import Counter
import re
k=Path(__file__).resolve().parents[1]/'knowledge'
def read(n): return json.loads((k/n).read_text(encoding='utf-8'))
r=read('master_rules.json'); s=read('source_rule_registry.json'); p=read('conflict_policies.json'); pal=read('palette_library.json')['palettes']
assert len(r)==240 and len({x['id'] for x in r})==240
assert len(s)==346 and len({x['id'] for x in s})==346
assert Counter(b['id'] for x in r for b in x['branches'])==Counter(x['id'] for x in s)
assert all(x['source_ids']==[b['id'] for b in x['branches']] for x in r)
assert len(p)==20 and len({x['id'] for x in p})==20
policy_ids={x['id'] for x in p}; family_ids={x['id'] for x in r}
assert all(x['conflict_policy_ids'] and set(x['conflict_policy_ids'])<=policy_ids for x in r)
assert all(set(x['family_ids'])<=family_ids for x in p)
assert len(pal)==348 and len({x['id'] for x in pal})==348
assert sum(len(x['colors']) for x in pal)==1032
assert all(x['color_count']==len(x['colors'])==len(x['digital_features']) and all(re.fullmatch(r'#[0-9A-Fa-f]{6}',c) for c in x['colors']) for x in pal)
assert len(read('mood_profiles.json'))==26 and len(read('regional_theme_profiles.json'))==3
assert len(read('input_dictionary.json'))==82
cases=json.loads((k.parent/'tests'/'acceptance_cases.json').read_text())
assert len(cases)==34 and len({x['id'] for x in cases})==34
print('PASS: 346 source IDs, 240 families, 20 policies, 348 palettes, 1032 swatches, 26 moods, 3 regional profiles, 82 original fields, 34 proposed cases. No inference tests executed.')
