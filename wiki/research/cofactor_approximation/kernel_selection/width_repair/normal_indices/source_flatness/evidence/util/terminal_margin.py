import json, sys
from pathlib import Path
import gmpy2
HERE = Path(__file__).resolve()
OUT = HERE.parents[1] / 'output'
sys.path.insert(0, str(HERE.parents[6] / 'companion_dynamics/evidence/util'))
from dynamics import advance, simple
for n in range(300):
    for t in (None, 1, 4, 17, 60):
        if not advance(n, t) == simple(n, t):
            raise AssertionError('exact evidence check failed')
rows = []
for h in range(2, 17, 2):
    H = h + 2
    r = (1 << h) - 1
    A = gmpy2.mpz(9) ** (1 << h) - 1 >> h + 3
    Z = 3 ** H * A - 1
    Y = 3 ** (H - 1) * A - 1
    n = (gmpy2.mpz(12) << 3 * r) - 3
    yy, ay, by, ly = advance(Y)
    if not yy == 0:
        raise AssertionError('exact evidence check failed')
    xx, ax, bx, lx = advance(Z, by)
    if not xx < n:
        raise AssertionError('exact evidence check failed')
    zz, az, bz, lz = advance(Z)
    if not zz == 0:
        raise AssertionError('exact evidence check failed')
    rows.append(dict(h=h, donor_clock=by, target_clock=bz, margin=by - bz, comparison_endpoint_bits=int(xx.bit_length()), comparison_clock=bx))
(OUT / 'terminal_margin.json').write_text(json.dumps(rows, indent=2) + '\n')
