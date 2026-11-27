"""Check the corrected all-positive and negative-forcing local-time bounds."""

from decimal import Decimal, localcontext
from fractions import Fraction
import json
from common import HERE, ASSETS, load, need, numerators


def check(multiplier, forcing, xs):
    m = min(xs)
    with localcontext() as ctx:
        ctx.prec = 70
        dec = lambda x: Decimal(x.numerator) / Decimal(x.denominator)
        z = dec(m)
        lam = sum(((1 + Decimal(forcing) / (multiplier * dec(x))).ln() for x in xs))
        S = sum((dec(m / x) for x in xs))
        if forcing == 1:
            lower = multiplier * z * lam
            upper = (multiplier * z + Decimal('0.5')) * lam
        else:
            lower = (multiplier * z - 1) * -lam
            upper = multiplier * z * -lam
        need(lower <= S <= upper, 'lower <= S <= upper')
        return dict(
            multiplier=multiplier,
            forcing=forcing,
            minimum=str(m),
            S=float(S),
            bounds=[float(lower), float(upper)],
        )


rows = []
for a in range(2, 15):
    x = Fraction(1, 2**a - 3)
    rows.append(check(3, 1, [x]))
for mult, force, xs in [
    (3, -1, [5, 7]),
    (3, -1, [17, 25, 37, 55, 41, 61, 91]),
    (5, 1, [13, 33, 83]),
    (5, 1, [17, 43, 27]),
]:
    rows.append(check(mult, force, list(map(Fraction, xs))))
with localcontext() as ctx:
    ctx.prec = 60
    m = Decimal(1) / 13
    lam = (Decimal(16) / 3).ln()
    bad_upper = 3 * m * lam / (1 - 1 / (6 * m))
    need(bad_upper < 0, 'bad_upper < 0')
result = dict(
    checks=rows,
    original_unqualified_bound_counterexample={
        'word': [4],
        'minimum': '1/13',
        'S': 1,
        'proposed_upper': float(bad_upper),
    },
)
(HERE / 'local_time.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result), flush=True)
