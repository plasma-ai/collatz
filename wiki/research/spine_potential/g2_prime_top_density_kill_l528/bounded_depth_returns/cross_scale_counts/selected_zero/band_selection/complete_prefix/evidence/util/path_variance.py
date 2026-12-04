"""First test of the shared past-variance bound along a complete q27 path."""

from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
import json

with redirect_stdout(StringIO()):
    import variance_certificate as vc

from locations import OUTPUT as HERE

vc.need(4 * 3**54 >= 2**87 and 4 * 3**51 < 2**87, 'full L4967 pair path cut at B91')
steps = []
for s, ell in enumerate((0, 3, 6, 9)):
    bs = [vc.band_data(o, ell) for o in vc.objects]
    lower = vc.small['profiles'][ell]['bands']
    parents = []
    children = []
    marginals = []
    squares = []
    variances = []
    for b in (12, 18, 27, 40):
        groups = lower[str(b)]
        parents.append(sum(v[0] for _, v in groups))
        children.append(sum(v[3] for _, v in groups))
        marginals.append(Q(children[-1]))
        squares.append(Q(0))
        variances.append(Q(0))
    for row in bs:
        parents.append(row['E'][0])
        children.append(row['E'][3])
        marginals.append(row['R'])
        squares.append(row['F'])
        variances.append(row['V'])
    weight = Q(1, 27 ** (17 - s))
    steps.append(
        dict(
            ell=ell,
            weight=weight,
            R=marginals,
            Q=squares,
            V=variances,
            marginal_defect=vc.psi(marginals) - Q(vc.psi(parents), 27),
            actual_defect=vc.psi(children) - Q(vc.psi(parents), 27),
        )
    )

# From ell12 onward every smaller band has no selected edge. The last band
# is not asserted empty; it alone contributes no distinct-band pair.
# Treat each known-zero smaller band exactly, setting R=C=Q=V=0.
# This is permitted at each step; do not charge an artificial Q for that band.
vc.need(
    all(v[3] == 0 for b, g in vc.small['profiles'][9]['bands'].items() for _, v in g),
    'smaller bands vanish at ell12, monotonically thereafter',
)
B = [Q(0)] * 4 + [r['root'] for r in vc.budgets]
for i in range(6):
    vc.need(
        sum(s['V'][i] for s in steps) <= B[i],
        'one variance budget across all used cuts',
    )
baseline = sum(s['weight'] * max(Q(0), s['marginal_defect']) for s in steps)
actual = sum(s['weight'] * max(Q(0), s['actual_defect']) for s in steps)
linear = Q(0)
quadratic = Q(0)
for i in range(6):
    for j in range(6):
        if i == j:
            continue
        sq = B[j] * sum(s['weight'] ** 2 * s['R'][i] ** 2 * s['Q'][j] for s in steps)
        linear += 2 * vc.sqrt_upper(sq, scale=2**160)
    for j in range(i + 1, 6):
        sq = B[i] * B[j] * max(s['weight'] ** 2 * s['Q'][i] * s['Q'][j] for s in steps)
        quadratic += 2 * vc.sqrt_upper(sq, scale=2**160)
bound = baseline + linear + quadratic
vc.need(actual <= bound, 'pathwise correction bound')
vc.need(
    actual == 0 and baseline == 0 and 0 < bound < Q(2264, 10**13),
    'nonvacuous complete-path certificate scope',
)


def enc(x):
    if isinstance(x, Q):
        return str(x)
    raise TypeError(type(x).__name__)


out = dict(
    labels=[12, 18, 27, 40, 60, 91],
    blocks=18,
    last_ell=54,
    root_budgets=B,
    steps=steps,
    actual_weighted_error=actual,
    marginal_positive_error=baseline,
    linear_upper=linear,
    quadratic_upper=quadratic,
    total_upper=bound,
    total_upper_approx=float(bound),
    standing='Finite first test of a uniform inequality; no uniform arithmetic bound on its right side is proved.',
)
(HERE / 'path_variance_result.json').write_text(
    json.dumps(out, indent=2, default=enc) + '\n'
)
print(
    json.dumps(
        {
            k: out[k]
            for k in (
                'blocks',
                'last_ell',
                'actual_weighted_error',
                'marginal_positive_error',
                'total_upper',
                'total_upper_approx',
            )
        },
        indent=2,
        default=enc,
    )
)
