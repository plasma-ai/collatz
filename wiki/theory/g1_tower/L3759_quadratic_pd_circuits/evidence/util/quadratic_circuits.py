"""Exact quadratic-circuit template and its consecutive-even repair.

Block depths r,s,D, then q zero-depth blocks. At the final head enforce
eta_final = w**k eta_2**2 with the time-forced k. Every retained root is
checked against its actual positive integer orbit, including all returns.
"""
from fractions import Fraction as Q
from math import isqrt, lcm
from pathlib import Path
import json
OUT = Path(__file__).resolve().parents[1] / 'output'

def v2(n):
    return (n & -n).bit_length() - 1

def roots(a, b, c):
    if not a:
        return [-c / b] if b else []
    den = lcm(a.denominator, b.denominator, c.denominator)
    a, b, c = (int(v * den) for v in (a, b, c))
    disc = b * b - 4 * a * c
    if disc < 0:
        return []
    root = isqrt(disc)
    if root * root != disc:
        return []
    return sorted({Q(-b + root, 2 * a), Q(-b - root, 2 * a)})

def test(s, D, q, z):
    b = Q(3 ** s + 2 ** (s + 1), 2 ** (s + 2))
    V = (z - b) * Q(2 ** (s + 2), 3 ** s)
    if V <= 0 or V.denominator != 1 or V.numerator % 2 == 0:
        return []
    u, r, out = (int(V), 0, [])
    while True:
        n = 2 ** r * u - 1
        if n > 0:
            x, t, heads, good = (n, 0, [], True)
            for d in [r, s, D] + [0] * q:
                if v2(x + 1) != d:
                    good = False
                    break
                heads.append((t, x + 1, d))
                for _ in range(d):
                    require(x % 2, 'exact mathematical obligation')
                    x = (3 * x + 1) // 2
                    t += 1
                require(x % 2 == 0, 'exact mathematical obligation')
                x //= 2
                t += 1
            if good:
                heads.append((t, x + 1, v2(x + 1)))
                t2, z2, _ = heads[2]
                k = t - 2 * t2
                require(z2 == z, 'exact mathematical obligation')
                require(Q((x + 1) * (n + 1)) == Q(3, 2) ** k * z2 ** 2, 'exact mathematical obligation')
                out.append(dict(n=n, r=r, s=s, D=D, q=q, k=k, final_depth=v2(x + 1), heads=heads))
        if u % 3:
            break
        u //= 3
        r += 1
    return out

def main():
    rows, root_count = ([], 0)
    for s in range(31):
        b = Q(3 ** s + 2 ** (s + 1), 2 ** (s + 2))
        for D in range(51):
            for q in range(11):
                C, e = (Q(3 ** D, 2 ** (D + 1 + q)), 1 - Q(1, 2 ** (q + 1)))
                aa, bb, cc = (C * (1 - Q(3) ** (q - 1)), e - C * b, -e * b)
                for z in roots(aa, bb, cc):
                    if z > 0:
                        root_count += 1
                        rows.extend(test(s, D, q, z))
    rows.sort(key=lambda r: (-r['final_depth'], -r['D'], r['n']))
    q1_table = []
    for s in range(6):
        b = Q(3 ** s + 2 ** (s + 1), 2 ** (s + 2))
        for D in range(4):
            den = 3 - Q(3, 2) ** D * b
            if den <= 0:
                continue
            z = 3 * b / den
            V = (z - b) * Q(2 ** (s + 2), 3 ** s)
            q1_table.append(dict(s=s, D=D, z=str(z), V=str(V)))
    require({(r['n'], r['r'], r['s'], r['D'], r['q']) for r in rows} == {(97, 1, 1, 3, 1), (146, 0, 1, 3, 1)}, 'exact mathematical obligation')
    result = dict(bounds=dict(s_max=30, D_max=50, q_max=10), positive_rational_roots=root_count, actual_integer_cases=rows, complete_q1_table=q1_table, all_q_classification_requires_written_proof=True)
    (OUT / 'quadratic_circuits.json').write_text(json.dumps(result, indent=2) + '\n')
    print('positive rational roots', root_count, 'actual cases', len(rows), flush=True)
    for row in rows[:30]:
        print(row, flush=True)
    exact_one = [r for r in rows if r['q'] == 1]
    return result
if __name__ == '__main__':
    main()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
