"""Finite exact checks of the prefix/full-content pair with ternary denominators."""
from checks import require
from fractions import Fraction as F
import json
import math
from endpoint_centers import LOCAL, H, price

def main():
    count = ternary = 0
    for Ne, Se in [(0, 0), (2, 3)]:
        for me in [1, 5, 7]:
            q0 = F((1 << Ne) * me, 3 ** Se) - 1
            for L in range(1, 5):
                for T in range(1, 5):
                    for m in [1, 5, 13]:
                        for s in range(L):
                            for z in range(3):
                                for w in [0] if z else range(T):
                                    for r in [1, 5, 7]:
                                        if math.gcd(r, me) != 1:
                                            continue
                                        for b in [1, 2, 5, 7]:
                                            if math.gcd(b, r) != 1 or (s and b % 2 == 0):
                                                continue
                                            d = (1 << s) * 3 ** z * r
                                            u = me * 3 ** w * b - m * d
                                            q = F(u, d)
                                            require(q.denominator == d, 'endpoint_cover_formula_check: q.denominator == d')
                                            p = price(1, m, Ne + L, Se + T, q0, q)
                                            P = 3 ** (T + z - w) * r
                                            Q = (1 << L - s) * b - P
                                            require(int(p['P']) == P and int(p['Q']) == Q, "endpoint_cover_formula_check: int(p['P']) == P and int(p['Q']) == Q")
                                            require(int(p['paid']) == 2 * H(q0) * H(q) * abs(Q), "endpoint_cover_formula_check: int(p['paid']) == 2 * H(q0) * H(q) * abs(Q)")
                                            count += 1
                                            ternary += bool(z)
    result = dict(full_pair_checks=count, positive_ternary_denominator_checks=ternary)
    (LOCAL / 'endpoint_cover_formula_check.json').write_text(json.dumps(result, indent=2) + '\n')
    print(result, flush=True)
if __name__ == '__main__':
    main()
