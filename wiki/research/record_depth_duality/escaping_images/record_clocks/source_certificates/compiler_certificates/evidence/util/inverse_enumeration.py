"""Direct word enumeration checks the inverse recurrence on every small residue."""

from fractions import Fraction as F
from itertools import combinations
from util.inverse_thresholds import value


def check(H):
    emax = []
    for j in range(1, H + 1):
        U = 2 * F(3, 2) ** j - 1
        e = 0
        while 2 ** (e + 1) <= 13 * U:
            e += 1
        emax.append(e)
    maxlen = H + sum(emax)
    mod = 3**H
    best = {}
    tested = 0
    for n in range(H, maxlen + 1):
        inverse = pow(2**n, -1, mod)
        for ones in combinations(range(n), H):
            B = sum((2**pos * 3 ** (H - 1 - j) for j, pos in enumerate(ones)))
            a = B * inverse % mod
            theta = F(mod + B, 2**n)
            if a not in best or theta > best[a]:
                best[a] = theta
            tested += 1
    for a in range(mod):
        actual = value(H, a)
        if a % 3 == 0:
            if not (a not in best and actual is None):
                raise ArithmeticError(
                    'Certificate obligation failed: a not in best and actual is None'
                )
        elif not actual[0] == best[a]:
            raise ArithmeticError('Certificate obligation failed: actual[0] == best[a]')
    return dict(
        H=H, complete_length_bound=maxlen, native_words=tested, unit_residues=len(best)
    )
