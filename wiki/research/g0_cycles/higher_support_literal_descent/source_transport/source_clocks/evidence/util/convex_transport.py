"""Exact closed phase transport to actual-value band words.

All K source strands advance once per target row; target mass must be a
power of two. This is a test of a sufficient convex literal construction,
not a source-independent obstruction or a coverage theorem.
"""
import json
from fractions import Fraction as F
from math import gcd, lcm

from quotient_recovery import cycle, require, carry
from band_seeds import band


def power2(a):
    return F(1 << a) if a >= 0 else F(1, 1 << -a)


def solve(a, b):
    n = len(a)
    aug = [[F(t) for t in row] + [F(y)] for row, y in zip(a, b)]
    piv = []
    for col in range(n):
        row = next((r for r in range(len(piv), n) if aug[r][col]), None)
        if row is None:
            continue
        r = len(piv)
        aug[row], aug[r] = aug[r], aug[row]
        p = aug[r][col]
        aug[r] = [x / p for x in aug[r]]
        for j in range(n):
            if j != r and aug[j][col]:
                p = aug[j][col]
                aug[j] = [x - p * z for x, z in zip(aug[j], aug[r])]
        piv.append(col)
    if any(not any(row[:-1]) and row[-1] for row in aug):
        return {'rank': len(piv), 'inconsistent': True}, None
    if len(piv) != n:
        return {'rank': len(piv), 'inconsistent': False}, None
    ans = [aug[i][-1] for i in range(n)]
    require(all(sum(x * y for x, y in zip(row, ans)) == v for row, v in zip(a, b)),
            'exact transport linear system')
    return {'rank': n}, ans


def test_target(w, v, m=3, b=1):
    K = len(w)
    require(len(v) == K and sum(v) == sum(w), 'same anchored counts')
    xs, ys = cycle(w, m, b), cycle(v, m, b)
    s, t = [0], [0]
    for e, f in zip(w, v):
        s.append(s[-1] + e)
        t.append(t[-1] + f)
    rows = []
    for i in range(K):
        row = []
        for j in range(K):
            ij = i + j
            shift = s[ij % K] + (ij // K) * s[-1] - s[j] - s[i]
            row.append(power2(shift))
        rows.append(row)
    qs = [power2(t[i] - s[i]) for i in range(K)]
    result, ws = solve(rows, qs)
    result.update({'word': w, 'target': v, 'source_q': xs[0].denominator,
                   'target_q': ys[0].denominator, 'source_range': [str(min(xs)), str(max(xs))],
                   'target_range': [str(min(ys)), str(max(ys))]})
    if ws is None:
        return result
    require(sum(ws) == 1, 'initial mass one')
    denominator = lcm(*(z.denominator for z in ws))
    D = abs((1 << sum(w)) - m ** K)
    states = []
    for i in range(K):
        cs = [ws[j] * rows[i][j] / qs[i] for j in range(K)]
        require(sum(cs) == 1, 'every target forcing is unit mass')
        yy = sum(cs[j] * xs[(i + j) % K] for j in range(K))
        require(yy == ys[i], 'both target incident rows and seam reconstructed')
        states.append(cs)
        for j in range(K):
            nxt = (i + 1) % K
            # Independently recompute next phase weights, including final wrap.
            cc = ws[j] * rows[nxt][j] / qs[nxt]
            require(cc == cs[j] * power2(w[(i + j) % K] - v[i]),
                    'periodic strand recurrence')
    result.update({'weights': list(map(str, ws)), 'positive': all(z >= 0 for z in ws),
                   'strict_positive': all(z > 0 for z in ws),
                   'negative_count': sum(z < 0 for z in ws),
                   'denominator': denominator, 'denominator_D_gcd': gcd(denominator, D),
                   'nonzero_weights': sum(z != 0 for z in ws)})
    return result


def main():
    out = []
    for name, w, m, b in [
        ('retained', (1,) * 12 + (2, 3, 7), 3, 1),
        ('quotient269', tuple(map(int, '1111125114')), 3, 1),
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('five1', (1, 4), 5, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
        ('offset281', (5, 1, 2, 3), 3, 281),
    ]:
        original = w
        seen = {w}
        for stage in range(1, 5):
            v, _ = band(w, m, b)
            if v in seen:
                break
            seen.add(v)
            full_v = v * (len(original) // len(v))
            r = test_target(original, full_v, m, b)
            r.update({'name': name, 'stage': stage, 'original_target': True})
            out.append(r)
            if w != original:
                r = test_target(w, v * (len(w) // len(v)), m, b)
                r.update({'name': name, 'stage': stage, 'original_target': False})
                out.append(r)
            w = v
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
