"""Certified finite one-sided return gaps for log_2(3), S<=10^6.

The enumeration uses enclosing rational logarithms and integer comparisons.
It is a finite refinement, never a uniform irrationality measure.
"""
from paths import ROOT, OUT, ASSETS
from checks import require
import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path
source = ROOT / Path('wiki/theory/g1_tower/L328_rhin87_effective_measure/evidence/main.py')
spec = importlib.util.spec_from_file_location('rhin_measure_evidence', source)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def main():
    ln2, ln3 = mod.ln_brackets(100)
    low, high = (ln3[0] / ln2[1], ln3[1] / ln2[0])
    scale = 1 << 128
    low_num = (low * scale).numerator // (low * scale).denominator
    high_num = -((-high * scale).numerator // (-high * scale).denominator)
    require(F(low_num, scale) < low < high < F(high_num, scale), 'F(low_num, scale) < low < high < F(high_num, scale)')
    records = []
    best = None
    rows = []
    for q in range(1, 1000001):
        floorlow = low_num * q // scale
        floorhigh = high_num * q // scale
        require(floorlow == floorhigh, 'floorlow == floorhigh')
        p = floorlow + 1
        ell = p * scale - high_num * q
        up = p * scale - low_num * q
        require(0 < ell < up, '0 < ell < up')
        if best is None or ell < best[1]:
            require(best is None or up < best[0], 'best is None or up < best[0]')
            best = (ell, up, p, q)
            records.append(dict(N=p, S=q, gap_lower=str(F(ell, scale)), gap_upper=str(F(up, scale))))
        if q in (10, 100, 1000, 10000, 100000, 1000000):
            lower = ln2[0] * F(best[0], 2 * scale)
            rows.append(dict(S_max=q, best_N=best[2], best_S=best[3], return_deficit_lower=str(lower), bound_bits=-math.log2(float(lower))))
    result = dict(checked_denominators=1000000, records=records, table=rows)
    (OUT / 'return_cf.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(dict(records=[(r['N'], r['S']) for r in records], table=[{k: v for k, v in r.items() if k != 'return_deficit_lower'} for r in rows]), indent=2))
if __name__ == '__main__':
    main()
