"""The whole cap path retains absent selected minima on all cycle roots."""
from .common import need, ASSETS, OUTPUT
from fractions import Fraction as Q
import math
from .cap_lifts import cap_basis
from .lattice import Source

def main():
    cases = [('native', 5, Q(2, 3), 3), ('signed', 7, Q(2, 3), -9), ('quinary', 7, Q(2, 5), 4)]
    for name, m, rho, C in cases:
        N = 2 * m - 2
        if name == 'native':
            c = [2 ** k for k in range(N + 2)]
        elif name == 'signed':
            c = [2 ** (k // 2) if k % 2 == 0 else 0 for k in range(N + 2)]
        else:
            c = [7 * 8 ** (k // 2 - 1) if k > 0 and k % 2 == 0 else 0 for k in range(N + 2)]
        src = Source(c, C)
        missing = []
        for o in range(m - 2, -1, -1):
            caps = (m - 1 + o, m - 2, m - 2 - o)
            bs = cap_basis(src, caps, N)
            D = max(caps)
            vals = [sum((a * (-C) ** j * rho ** k for j, p in enumerate(A) for k, a in enumerate(p))) for A in bs]
            cleared = [v * rho.denominator ** D for v in vals]
            need(all((v.denominator == 1 for v in cleared)), 'all((v.denominator == 1 for v in cleared))')
            g = math.gcd(*(int(v) for v in cleared))
            if not g:
                missing.append(o)
        need(0 in missing and m - 2 not in missing, '0 in missing and m - 2 not in missing')
        print(name, 'm', m, 'source', C, 'absent cap stages o=', missing)
if __name__ == '__main__':
    main()
