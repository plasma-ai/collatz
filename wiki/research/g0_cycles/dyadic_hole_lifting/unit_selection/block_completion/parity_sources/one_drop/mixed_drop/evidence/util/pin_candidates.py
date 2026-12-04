"""Exact rational roots of the weight-pinning polynomial; no cycle claim."""
from fractions import Fraction as F
from math import isqrt, lcm
from collections import Counter, defaultdict
import json
import sys


def p2(e):
    return F(2) ** e


def near(x):
    e = x.numerator.bit_length() - x.denominator.bit_length()
    return [i for i in range(e - 2, e + 3) if x / 2 <= p2(i) <= 2 * x]


def roots(a, b, c):
    den = lcm(a.denominator, b.denominator, c.denominator)
    a, b, c = (int(t * den) for t in (a, b, c))
    if not a:
        return [] if not b else [F(-c, b)]
    d = b * b - 4 * a * c
    if d < 0:
        return []
    sq = isqrt(d)
    if sq * sq != d:
        return []
    return sorted(set((F(-b + sq, 2 * a), F(-b - sq, 2 * a))))


def is_dyadic(x):
    n, d = abs(x.numerator), x.denominator
    return n > 0 and n & (n - 1) == 0 and d & (d - 1) == 0


def candidates(limit):
    for n in range(1, limit + 1):
        for m in range(limit - n + 1):
            for S in range(n, 3 * n + 1, 2):
                p = F(3**n, 2**S)
                for T in range(m, 3 * m + 1, 2):
                    sig = F(3**(m + 1), 2**T)
                    for i in near(p):
                        mu = p2(i)
                        for j in near(1 / sig):
                            nu = p2(j)
                            pis = (mu, p, nu * p * sig)
                            if max(pis) > 2 * min(pis):
                                continue
                            # WR1: multiply PIN by -Q^2/sigma.
                            rr = roots((p - 1)*nu, 1-p*mu, (mu-1)*p*sig)
                            for q in rr:
                                if q and not (mu == 1 == q*nu):
                                    yield ('WR1', n, m, S, T, i, j, q)
                    for i in near(1 / sig):
                        u = p2(i)
                        for j in near(1 / (sig*p)):
                            v = p2(j)
                            pis = (F(1), sig*u, sig*p*v)
                            if max(pis) > 2 * min(pis):
                                continue
                            rr = roots(v-u, sig*(p*u-v), sig*(1-p))
                            for q in rr:
                                if q and not (1 == q*u == q*v):
                                    yield ('WR2', n, m, S, T, i, j, q)


def main():
    limit = int(sys.argv[1])
    recs = list(candidates(limit))
    byroot = defaultdict(list)
    for rec in recs:
        byroot[str(rec[-1])].append(rec[:-1])
    out = dict(limit=limit, count=len(recs), distinct=len(byroot),
               nondyadic=sum(not is_dyadic(rec[-1]) for rec in recs),
               multiplicities=Counter(len(v) for v in byroot.values()),
               roots=dict(byroot))
    with open(sys.argv[2], 'w') as f:
        json.dump(out, f, indent=2)
    print({k: v for k, v in out.items() if k != 'roots'}, flush=True)
    print('largest', sorted(((len(v), k, v[:2]) for k, v in byroot.items()), reverse=True)[:12], flush=True)


if __name__ == '__main__':
    main()
