"""Small exact witnesses from the symbolic AB / primitive intersection."""
from collections import Counter
from pathlib import Path
import json
import sys
from locations import ROOT, PAID, OUT, ASSETS
BASE = OUT
from repetition_audit import affine, path
rows = json.loads((BASE / 'ab_primitive_search_32.json').read_text())['compatible']
rows.sort(key=lambda r: (r['o'], r['word']))
minimal = []
for row in sorted(rows, key=lambda r: len(r['AB_context'])):
    if row['word'] in ('1', '110'):
        continue
    code = ''.join((c.replace('?', '') for c in row['AB_context']))
    if not any((code.endswith(p['pattern']) for p in minimal)):
        minimal.append({'pattern': code, 'word': row['word']})
fresh = [r for r in rows if r['word'] not in ('1', '110', '111100', '111110010')]
out = {'by_odd_count': dict(sorted(Counter((r['o'] for r in rows)).items())), 'minimal_patterns': minimal, 'first_new': []}
for row in fresh[:6]:
    code = ''.join((c.replace('?', '') for c in row['AB_context']))
    w = ''.join(('1' if c == 'A' else '110' for c in code))
    p, q, b = affine(w)
    z = b * pow(q, -1, p) % p
    m = (q * z - b) // p
    if not (z > 0 and m > 0):
        raise AssertionError('Exact obligation failed: z > 0 and m > 0')
    xs, cs, bd, ws = path(m, len(w))
    if not (xs[-1] == z and ws == ['1' if c == 'A' else '110' for c in code]):
        raise AssertionError("Exact obligation failed: xs[-1] == z and ws == ['1' if c == 'A' else '110' for c in code]")
    pv, qv, bv = affine(row['word'])
    parent = (qv * z - bv) // pv
    if not (qv * z - bv) % pv == 0:
        raise AssertionError('Exact obligation failed: (qv * z - bv) % pv == 0')
    vx, vc, vbd, vws = path(parent, len(row['word']))
    if not (vx[-1] == z and vws == [row['word']]):
        raise AssertionError("Exact obligation failed: vx[-1] == z and vws == [row['word']]")
    out['first_new'].append(row | {'AB_word': code, 'source': m, 'endpoint': z, 'parent': parent})
print('compatible by odd count', out['by_odd_count'])
print('minimal forced branch patterns', len(minimal), minimal[:25])
print('first new', out['first_new'][0])
(BASE / 'gadget_summary.json').write_text(json.dumps(out, indent=2) + '\n')
