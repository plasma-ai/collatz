"""Crosscheck count-compressed reference against full common-interval tree."""
from util.require import require
from pathlib import Path
import json
from util.reference_volume import construct
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
tree = json.loads((OUT / 'common_intervals.json').read_text())
rows = []
for item in tree:
    h = item['h']
    r = construct(h, homogeneous_clock=True)
    require(r['sqrt_coefficients_lower'] == r['sqrt_coefficients_upper'], "reference_checks.py:13 r['sqrt_coefficients_lower'] == r['sqrt_coefficients_upper']")
    lo = int(r['lower_scaled']) << h - 1
    hi = int(r['upper_scaled']) << h - 1
    tl = int(item['homogeneous_volume_lo_scaled']) << r['scale_bits'] - item['scale_bits']
    th = int(item['homogeneous_volume_hi_scaled']) << r['scale_bits'] - item['scale_bits']
    require(lo <= th and tl <= hi, 'reference_checks.py:18 lo <= th and tl <= hi')
    r['tree_bracket_overlap'] = True
    rows.append(r)
    print('TREE CROSSCHECK', h, r['normalized_lower_approx'] * (1 << h - 1), flush=True)
for h in (71, 75, 90, 102, 128):
    r = construct(h, homogeneous_clock=True)
    require(r['sqrt_coefficients_lower'] == r['sqrt_coefficients_upper'], "reference_checks.py:24 r['sqrt_coefficients_lower'] == r['sqrt_coefficients_upper']")
    rows.append(r)
    print('HIGH', h, r['normalized_lower_approx'], r['two_count_groups'], flush=True)
    (OUT / 'reference_checks.json').write_text(json.dumps(rows, indent=2) + '\n')
print('PASS', flush=True)
