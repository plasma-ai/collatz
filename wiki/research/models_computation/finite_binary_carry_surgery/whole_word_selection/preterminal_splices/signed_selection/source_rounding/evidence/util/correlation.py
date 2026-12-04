"""Autocorrelation first test at one fixed close-power signature."""
from .common import require
from math import gcd
from .common import data, phases
from .geometric import word, odd_phases, check
from .midpoint import necklace

def weak_compositions(total, count):
    if count == 1:
        yield [total]
    else:
        for first in range(total + 1):
            for tail in weak_compositions(total - first, count - 1):
                yield ([first] + tail)

def correlation_certificate(gaps, prime):
    k = len(gaps)
    c = [(a - 1) // 2 for a in gaps]
    h = sum(c)
    roots = [u for u in range(1, prime) if 3 * u * u % prime == 2 % prime]
    roots = [u for u in roots if pow(u, k, prime) * pow(2, h, prime) % prime == 1]
    if not roots:
        return None
    lam = roots[0]
    t = [1]
    for v in c:
        t.append(t[-1] * lam * pow(2, v, prime) % prime)
    require(t[-1] == 1, 't[-1] == 1')
    t.pop()
    corr = [sum((t[i] * t[(i + r) % k] for i in range(k))) % prime for r in range(k)]
    _, S, _ = data(word(gaps))
    require(S % prime == pow(3, k - 1, prime) * corr[0] % prime, 'S % prime == pow(3, k - 1, prime) * corr[0] % prime')
    for r in range(k):
        b = [(gaps[i] + gaps[(i + r) % k]) // 2 for i in range(k)]
        _, SS, _ = data(word(b))
        factor = pow(3, k - 1, prime) * pow(pow(lam, r, prime) * pow(2, sum(c[:r]), prime), -1, prime)
        require(SS % prime == factor * corr[r] % prime, 'SS % prime == factor * corr[r] % prime')
    return dict(prime=prime, lam=lam, t=t, correlations=corr)

def main():
    counts = dict(necklaces=0, chamber=0, paid=0, with_pass=0, without_pass=0)
    failures = []
    for c in weak_compositions(5, 17):
        g = [1 + 2 * v for v in c]
        if tuple(g) != necklace(g):
            continue
        counts['necklaces'] += 1
        x = odd_phases(g)
        if min(x) < 3:
            continue
        counts['chamber'] += 1
        A, S, Q = data(word(g))
        D = Q - A
        paid = gcd(D, S)
        if paid == 1:
            continue
        counts['paid'] += 1
        passed = []
        residues = []
        for r in range(1, 17):
            b = [(g[i] + g[(i + r) % 17]) // 2 for i in range(17)]
            _, SS, _ = data(word(b))
            residues.append(SS % paid)
            if SS % paid == 0:
                passed.append(r)
        if passed:
            counts['with_pass'] += 1
        else:
            counts['without_pass'] += 1
            if len(failures) < 3:
                records = [check(g, r) for r in range(1, 17)]
                require(all((not rec['native_integral'] for rec in records)), "all((not rec['native_integral'] for rec in records))")
                failures.append(dict(gaps=g, D=D, paid=paid, d=D // paid, min_unit=str(min(x)), max_unit=str(max(phases(word(g)))), residues=residues, correlation=correlation_certificate(g, 71)))
    print('fixed-signature-full-gap-shapes', counts, flush=True)
    print('failures', failures, flush=True)
    print('small-source-correlation', correlation_certificate([1, 5], 5))
