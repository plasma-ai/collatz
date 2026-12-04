"""Independent direct bounded-domain check of the fixed-jump divisor compiler."""

from fractions import Fraction as F
from nb import P, core
from jump_guards import all_guards

h, k = (8, 5)
lam = F(3**k, 2**h)
bound = 64
r = all_guards(h, k)
expected = {g for g in r['guards'] if g[0] <= bound and g[1] <= bound}
actual = set()
for x in range(1, bound + 1):
    for y in range(1, bound + 1):
        by = {}
        for a in P:
            for b in P:
                rho = F(y + b, x + a)
                if core(rho.denominator) != 1:
                    continue
                by.setdefault(rho, []).append((a, b))
        for rho, ps in by.items():
            sigma = lam * rho
            for a, b in ps:
                for c, d in by.get(sigma, []):
                    if a == c or b == d:
                        continue
                    actual.add(
                        (x, y, a, b, c, d, str(rho), str(sigma), core(rho.numerator))
                    )
if not expected == actual:
    raise ArithmeticError('Failed exact obligation: expected == actual')
U, V = (3**665, 2**1054)
if not (U > V and (U - V) * 304642 < 270 * V):
    raise ArithmeticError(
        'Failed exact obligation: U > V and (U - V) * 304642 < 270 * V'
    )
print(
    dict(
        jump=[h, k],
        box=[bound, bound],
        guards=len(actual),
        compiler_agrees=True,
        large_jump_passes_coarse_height_test=True,
    )
)

if len(actual) != 184:
    raise ArithmeticError('Pointwise guard count changed')
