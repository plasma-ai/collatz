"""First test of an additional arbitrary-run offset supplier."""
from paths import OUT, ASSETS
import json
import sys
from fractions import Fraction as F
from pathlib import Path
base = OUT
from core import counts
from heads import heads, forward_rational
table = json.loads((base / 'offset_match.json').read_text())['table']
out = []
for s in range(33):
    for t in range(1, 65):
        B = 'u' + 'o' * s + 'p' * t + 'u'
        ab, bb = counts(B)
        choices = []
        for ad, bd, D in heads(forward_rational(B, 0), 0):
            row = table.get(str(ab - ad))
            if row is not None and F(row['ratio']) < 1:
                choices.append(dict(D=D, **row))
        out.append(dict(s=s, t=t, choices=choices))
(base / 'parametric_suffix.json').write_text(json.dumps(out, indent=1))
print('paying pairs', [(x['s'], x['t'], min((F(y['ratio']) for y in x['choices']))) for x in out if x['choices']])
