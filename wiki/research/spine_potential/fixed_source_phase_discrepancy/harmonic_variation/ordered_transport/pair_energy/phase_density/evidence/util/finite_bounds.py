"""Exact all-scale first test for sup_z z F_n^{2,3}(z) <= 7/10.

Checks n=0,...,14. Every infinite source tail and z>=12*L is analytic.
This finite-depth certificate is not an induction in n.
"""
from util.checks import check
import json
import math
B = 48
UNIT = 1 << B

def ceildiv(a, b):
    return (a + b - 1) // b

def upper_weight(o, n):
    radicand = 3 ** o << 4 * B >> n
    root = math.isqrt(math.isqrt(radicand))
    upper = root if root ** 4 << n == 3 ** o << 4 * B else root + 1
    check((upper - 1) ** 4 * 2 ** n < 3 ** o * UNIT ** 4
          <= upper ** 4 * 2 ** n, ('outward fourth root', n, o))
    return upper

def main():
    for n in range(15):
        Q = 3 ** (n + 1)
        L = 3 * 2 ** n
        nodes = []
        weights = {o: upper_weight(o, n) for o in range(n + 1)}
        for m in range(2, L, 3):
            x, o = (m, 0)
            for _ in range(n):
                odd = x % 2
                o += odd
                x = (x * (1 + 2 * odd) + odd) // 2
            nodes.append((x * 3 ** (n - o), weights[o]))
        nodes.sort()
        total = sum((w for _, w in nodes))
        prefix = 0
        dnum, dden = (0, 1)
        for r, w in nodes:
            prefix += w
            num, den = (prefix * Q, UNIT * L * r)
            check(2 * num <= den, (n, r, 'density bound failed', num / den))
            if num * dden > dnum * den:
                dnum, dden = (num, den)
        max_num, max_den, where = (0, 1, None)
        for k in range(12):
            poles = [ceildiv(w * Q * Q, (k * Q + r) ** 2) for r, w in nodes]
            extra = 0
            for r, w in nodes:
                for j in range(21):
                    extra += ceildiv(w * Q * Q, ((k + 1 + j) * Q + r) ** 2)
                extra += ceildiv(w * Q, (k + 21) * Q + r)
            suffix = sum(poles)
            prefix = 0
            for (r, w), pole in zip(nodes, poles):
                prefix += w
                suffix -= pole
                tnum = k * Q + r
                num = (k * total + prefix) * Q * Q + tnum * tnum * (suffix + extra)
                den = UNIT * L * tnum * Q
                check(10 * num <= 7 * den, (n, k, r, 'weak bound failed'))
                if num * max_den > max_num * den:
                    max_num, max_den, where = (num, den, [k, r, Q])
        check(25 * 10 < 7 * 36, '25 * 10 < 7 * 36')
        print(json.dumps(dict(n=n, exact_atom_checks=12 * len(nodes), finite_upper=max_num / max_den, where=where, density_upper=dnum / dden, density_bound='1/2', tail_upper='25/36', bound='7/10')), flush=True)
