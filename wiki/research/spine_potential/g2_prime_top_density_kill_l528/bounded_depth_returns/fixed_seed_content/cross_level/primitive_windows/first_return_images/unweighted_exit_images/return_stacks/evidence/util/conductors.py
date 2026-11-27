"""Exact tests of conductor generating functions and phase restrictions.

Run in the project environment; no asymptotic claim is inferred from these
finite checks. Generated reports use the explicit output path supplied by the entry point.
"""
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
import json
import sys
OWNER = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0, str(OWNER))
from first_return import pairs, block, form, val2
from delayed_image import coefficients, canonical
from long_delay import circuit

def vp(x, p):
    if x == 0:
        return 10 ** 9
    if isinstance(x, Q):
        return vp(x.numerator, p) - vp(x.denominator, p)
    out = 0
    while x % p == 0:
        out += 1
        x //= p
    return out

def factors(x):
    out = []
    p = 3
    while p * p <= x:
        if x % p == 0:
            e = vp(x, p)
            out.append((p, e))
            x //= p ** e
        p += 2
    if x > 1:
        out.append((x, 1))
    return out

def series(w, N, mult=3, beta=1):
    pr = pairs(w, N + 2, mult, beta)
    b = [2 ** i * row[2] for i, row in enumerate(pr)]
    L = (mult - 1) * w - beta
    f = [L] + [b[i + 1] - 3 * b[i] + 2 * b[i - 1] for i in range(1, N + 1)]
    r = [Q(w - beta, L)]
    for i in range(1, N + 1):
        r.append(-sum((f[j] * r[i - j] for j in range(1, i + 1))) / L)
    return (pr, f, r)

def main():
    counts = dict(retained_recurrences=0, convolution=0, phase_prefix=0, valuation_bounds=0, controls=0, depth_one_escape=0, newton_bounds=0)
    data = []
    for w in range(2, 102, 2):
        pr, f, r = series(w, 36)
        L = 2 * w - 1
        for n in range(1, 12):
            rr, d, J = coefficients(w, n)
            if not rr[1:] == r[:n - 1]:
                raise AssertionError('exact arithmetic obligation failed at source line 67')
            if not d == lcm(*(x.denominator for x in r[:n - 1])):
                raise AssertionError('exact arithmetic obligation failed at source line 68')
            counts['retained_recurrences'] += 1
        for i in range(37):
            if not sum((f[j] * r[i - j] for j in range(i + 1))) == (w - 1 if i == 0 else 0):
                raise AssertionError('exact arithmetic obligation failed at source line 71')
            counts['convolution'] += 1
        for p, ell in factors(L):
            modulus = p ** ell
            for N in range(1, 30):
                zeta_condition = all((x % modulus == 0 for x in f[1:N + 1]))
                phase_condition = all((pow(2, j, modulus) == 1 for j in range(1, N + 1) if pr[j][2] % 2 == 0))
                if not zeta_condition == phase_condition:
                    raise AssertionError('exact arithmetic obligation failed at source line 78')
                counts['phase_prefix'] += 1
            candidates = [(Q(ell - vp(f[j], p), j), j) for j in range(1, len(f)) if f[j] and vp(f[j], p) < ell]
            if candidates:
                lam, _ = max(candidates)
                complete = Q(ell, 1) / lam < len(f)
                for j, coeff in enumerate(r):
                    if not vp(coeff, p) >= -ell - lam * j:
                        raise AssertionError('exact arithmetic obligation failed at source line 87')
                    counts['valuation_bounds'] += 1
                if complete:
                    for N in range(len(r)):
                        qN = max((-vp(x, p) for x in r[:N + 1]))
                        if not lam * (N + 1) <= qN <= ell + lam * N:
                            raise AssertionError('exact arithmetic obligation failed at source line 92')
                        counts['newton_bounds'] += 1
                face = [j for slope, j in candidates if slope == lam]
                if len(face) == 1:
                    j0 = face[0]
                    for a in range((len(r) - 1) // j0 + 1):
                        if not vp(r[a * j0], p) == -ell - lam * a * j0:
                            raise AssertionError('exact arithmetic obligation failed at source line 98')
                if w in (2, 6, 8, 14, 22, 38, 86):
                    data.append(dict(w=w, p=p, ell=ell, lambda_exact=str(lam), slope_complete=complete, face=face, d_exponents=[max([0] + [-vp(x, p) for x in r[:n - 1]]) for n in range(1, 18)]))
            elif w in (2, 6, 8, 14, 22, 38, 86):
                data.append(dict(w=w, p=p, ell=ell, no_escape_in_prefix=True))
    for mult, beta in ((3, -1), (5, 1)):
        for w in range(2, 80, 2):
            if mult == 5 and w % 3 != 1:
                continue
            pr, f, r = series(w, 20, mult, beta)
            for i in range(21):
                if not sum((f[j] * r[i - j] for j in range(i + 1))) == (w - beta if i == 0 else 0):
                    raise AssertionError('exact arithmetic obligation failed at source line 113')
                counts['controls'] += 1
    for w in range(4, 4098, 2):
        m = 1
        while 3 ** m * (w - 3) >= 4 ** m:
            m += 1
        pr = pairs(w, 2 * m + 1)
        ee = any((pr[t][2] % 2 == 0 and pr[t + 1][2] % 2 == 0 for t in range(2 * m - 1)))
        if not (ee or pr[2 * m][2] in (2, 3)):
            raise AssertionError('exact arithmetic obligation failed at source line 123')
        counts['depth_one_escape'] += 1
    pp, ff = (3, [9, 3, 1])
    rr = [Q(1, 9)]
    for i in range(1, 40):
        rr.append(-sum((ff[j] * rr[i - j] for j in range(1, min(i, 2) + 1))) / 9)
    if not rr[2] == 0:
        raise AssertionError('exact arithmetic obligation failed at source line 131')
    for N in range(40):
        qN = max((-vp(x, pp) for x in rr[:N + 1]))
        if not N + 1 <= qN <= N + 2:
            raise AssertionError('exact arithmetic obligation failed at source line 134')
        counts['newton_bounds'] += 1
    y, e, K, n, u, tau = (38, 1, 3, 1, 77, 1)
    pr = pairs(y, 8)
    base, d, J = canonical(e, K, 8, n)
    dc = circuit(e, K, n)
    ub = form(base, pr, n)[0] // 3
    alpha = (tau * ub - u) // 2
    cc = [tau * a + alpha * b for a, b in zip(base, dc)]
    F = form(cc, pr, n)
    if not (F == (231, 230) and F[0] * y + F[1] == 9008):
        raise AssertionError('exact arithmetic obligation failed at source line 145')
    if not (form(cc, pr, 0)[0] % 2 and sum((x * pr[j][2] * 2 ** j for j, x in enumerate(cc))) == 0):
        raise AssertionError('exact arithmetic obligation failed at source line 146')
    if not Q(9008, max(map(abs, F))) > y:
        raise AssertionError('exact arithmetic obligation failed at source line 147')
    if not Q(2 ** val2(9008), sum(map(abs, F))) <= y:
        raise AssertionError('exact arithmetic obligation failed at source line 148')
    if not coefficients(6, 2)[1] == coefficients(6, 3)[1] == 11:
        raise AssertionError('exact arithmetic obligation failed at source line 150')
    repaired = [0, 1392, -1624, 240, 7]
    if not all((sum((repaired[j] * 2 ** (j + i) * pr[j + i][2] for j in range(5))) == 0 for i in (0, 1))):
        raise AssertionError('exact arithmetic obligation failed at source line 152')
    A, B = form(repaired, pr, 2)
    g = gcd(A, B)
    if not (A // g, B // g) == (57, -118):
        raise AssertionError('exact arithmetic obligation failed at source line 155')
    if not Q(2 ** val2((A * y + B) // g), (abs(A) + abs(B)) // g) == Q(2048, 175):
        raise AssertionError('exact arithmetic obligation failed at source line 156')
    z = 61356
    path = [z]
    letters = 0
    while z % 4 == 2 or z % 8 == 4:
        if z % 4 == 2:
            z = (3 * z + 2) // 4
            letters += 2
        else:
            z = (9 * z + 4) // 8
            letters += 3
        path.append(z)
    if not letters == 32:
        raise AssertionError('exact arithmetic obligation failed at source line 169')
    out = dict(counts=counts, conductors=data, max_norm_counterexample=dict(source=y, c=cc, F=F, value=9008, price=sum(map(abs, cc))), survivor=dict(path=path, letters=letters))
    dest = Path(sys.argv[1])
    dest.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
