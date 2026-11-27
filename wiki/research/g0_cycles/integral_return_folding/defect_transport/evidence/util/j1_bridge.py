"""First test linking the exact L0-Q state to the recoverable M_j family."""
from checks import require
from defect_transport import P, Q, data, decode, branch, compose
from fractions import Fraction as F
import json
C = (F(1, 108), F(17, 108))
hits = []
attempts = 0
for r in range(65):
    for s in range(2, 65):
        w = P * r + Q * s
        k, a, n, _ = data(w)
        for j in range(2, 65):
            attempts += 1
            b = 2 if j % 2 == 0 else 3
            kt, at = (k + j, a + b - 4)
            if kt > at:
                continue
            power = F(3) ** (j - 3)
            m = (power / F(2) ** (b - 2), (7 * power - 1) / F(2) ** (b - 1))
            nt = power * F(n, 4) + (7 * power - 1) * F(2) ** (a - 3) - F(17 * 3 ** kt, 108)
            if nt.denominator != 1:
                continue
            t = decode(int(nt), kt, at)
            if t is not None:
                require(compose(m, branch(w)) == compose(branch(t), C), 'compose(m, branch(w)) == compose(branch(t), C)')
                hits.append({'P_run': r, 'Q_run': s, 'j': j, 'target': t})
print(json.dumps({'attempts': attempts, 'hits': len(hits), 'first_hits': hits[:10]}, indent=2))
