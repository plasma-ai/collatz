from block_redistribution import need
"""Nonvacuous half-channel, cyclotomic and residue-order tests."""
from first_tests import C, factor, orbit, necklaces, lag_rows, TMP, matrix_mod, rank_mod_p
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter
import json

def compositions(k, a):
    if k == 1:
        if a >= 1:
            yield (a,)
        return
    for e in range(1, a - k + 2):
        for v in compositions(k - 1, a - e):
            yield ((e,) + v)

def val(x, p):
    if x == 0:
        return 999
    if isinstance(x, F):
        return val(x.numerator, p) - val(x.denominator, p)
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v

def half(w):
    k, A = (len(w), sum(w))
    if k % 2 or A % 2:
        return None
    for h in range(k):
        v = w[h:] + w[:h]
        if sum(v[:k // 2]) == A // 2:
            return v
    return None

def half_channel(kmax):
    stats = Counter()
    examples = {}
    for k in range(4, kmax + 1, 2):
        for a in range((3 ** k).bit_length(), 2 * k):
            if a % 2:
                continue
            Dh, E = (2 ** (a // 2) - 3 ** (k // 2), 2 ** (a // 2) + 3 ** (k // 2))
            for w in necklaces(k, a):
                v = half(w)
                if v is None:
                    continue
                stats['equal_half'] += 1
                cu, cv = (C(v[:k // 2]), C(v[k // 2:]))
                if (cu - cv) % E:
                    continue
                stats['full_E_cancel'] += 1
                X = orbit(w)
                rows = list(lag_rows(w))
                stats['with_lag'] += bool(rows)
                for row in rows:
                    stats['lag_rows'] += 1
                    Y = orbit(row['f'])
                    for p, s in factor(gcd(row['N'], E)).items():
                        stats['E_lag_prime'] += 1
                        need(val(X[0], p) >= 0, 'exact arithmetic check')
                        fail = val(Y[0], p) < 0
                        stats['E_lag_failure'] += fail
                        if fail and 'full_E_lag_failure' not in examples:
                            examples['full_E_lag_failure'] = dict(w=w, cut=v, cu=cu, cv=cv, Dh=Dh, E=E, X=list(map(str, X)), Y=list(map(str, Y)), row=row, p=p)
                if not rows and 'no_clock_after_full_E' not in examples:
                    examples['no_clock_after_full_E'] = dict(w=w, cut=v, cu=cu, cv=cv, Dh=Dh, E=E)
        print('half through', k, dict(stats), flush=True)
    return dict(stats=stats, examples=examples)

def spectral_repairs():
    examples = [((1, 1, 1, 1, 1, 2, 1, 1, 8), 29), ((1, 1, 1, 1, 1, 3, 1, 3, 1, 3), 13)]
    out = []
    for w, p in examples:
        k, a = (len(w), sum(w))
        D = 2 ** a - 3 ** k
        c = C(w)
        d = D // gcd(D, c)
        m = 3 if k == 9 else 2
        residues = [sum((pow(2, sum(w[:j]), p) * pow(3, -j, p) for j in range(r, k, m))) % p for r in range(m)]
        need(residues == [0] * m, 'exact arithmetic check')
        need(k - rank_mod_p(matrix_mod(w, p), p) >= m, 'exact arithmetic check')
        targets = []
        if a % m == 0:
            t, R = (k // m, a // m)
            Dh = 2 ** R - 3 ** t
            for v in compositions(t, R):
                targets.append(dict(w=v, C=C(v), admitted=d * C(v) % Dh == 0))
        out.append(dict(w=w, p=p, m=m, K=k, A=a, D=D, C=c, native=d, values=list(map(str, orbit(w, d))), residue_classes=residues, proper_count_possible=a % m == 0, targets=targets))
    return out

def one_digit():
    """Test the unqualified sentence that gcd(K,p-1)=1 gives full resonance."""
    stats = Counter()
    examples = {}
    for k in range(2, 13):
        for g in range(2, 11):
            for bits in product((0, 1), repeat=k):
                w = tuple((1 + g * b for b in bits))
                if w != min((w[i:] + w[:i] for i in range(k))):
                    continue
                if any((w == w[:h] * (k // h) for h in range(1, k) if k % h == 0)):
                    continue
                D = 2 ** sum(w) - 3 ** k
                if D <= 0:
                    continue
                for row in lag_rows(w):
                    for p, h in factor(row['N']).items():
                        if D % p:
                            continue
                        stats['incidences'] += 1
                        rho = pow(2, row['lo'], p ** h) * pow(3, -row['t'], p ** h) % p ** h
                        if gcd(k, p - 1) == 1 and rho != 1:
                            stats['false_full_resonance'] += 1
                            if not examples:
                                examples = dict(w=w, K=k, D=D, p=p, h=h, vD=val(D, p), row=row, rho=rho)
        if examples:
            break
    return dict(stats=stats, example=examples)
if __name__ == '__main__':
    out = dict(half_channel=half_channel(14), spectral=spectral_repairs(), resonance={'scope': 'optional finite probe, not run by this entry point'})
    (TMP / 'repairs.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out['spectral']), flush=True)
    print('resonance', out['resonance'], flush=True)
