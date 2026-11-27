"""Apply the source-paid bounds to one retained ordinary positive control.

The same stored 4094-bit source is kept at every prefix.  This is finite,
and its relation to an infinite 2-adic code is not an integer assertion.
"""
from repetition_audit import ROOT, TMP, certify, step, F
import json
data = json.loads((ROOT / 'wiki/research/spine_potential/paid_excursion/evidence/assets/repetition_avoider.json').read_text())
m = int(data['moving_source'])
w = ''.join(('1101' if c == '0' else '1110' for c in data['choices']))
x = m
for bit in w[:512]:
    if not x % 2 == int(bit):
        raise AssertionError('Exact obligation failed: x % 2 == int(bit)')
    x = step(x)
rows = []
for u in (32, 64, 128, 256, 512):
    row = certify(m, u)
    ratio = F(row['price_over_combined'])
    rows.append(row)
    print('u', u, 'N', row['N'], 'source_bits', m.bit_length(), 'combined_ratio', float(ratio), 'source_lower', row['overlap']['source_lower'])
if not F(rows[3]['price_over_combined']) > 200:
    raise AssertionError("Exact obligation failed: F(rows[3]['price_over_combined']) > 200")
(TMP / 'overlap_control.json').write_text(json.dumps(rows, indent=2) + '\n')
