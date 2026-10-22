"""The shell's real difficulty index is the SEAM COUNT r,
not the metric area mu.

Claim under test: for a defect supported on r distinct seams, the collapsed
object has exactly r+1 monomials.  So

    r = 1  ->  2 monomials  ->  L372's two-monomial mechanism, ALL magnitudes
    r = 2  ->  3 monomials  ->  L576's three-shift cover
    r >= 3 ->  4+ monomials ->  the 4-term S-unit frontier that L372 clause (ii)
                                already names as "the mechanism's true boundary"

and the letter-valid population -- the only part with cycle content -- is
measured here per (r, mu).
"""
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, islice, product
from math import comb
getcontext().prec = 120


def cf(n):
    y = Decimal(3).ln() / Decimal(2).ln()
    out = []
    for _ in range(n):
        a = int(y); out.append(a); y = 1 / (y - a)
    return out


CF = cf(14)
CONV, pm, qm, pn, qn = [(CF[0], 1)], 1, 0, CF[0], 1
for a in CF[1:]:
    pm, qm, pn, qn = pn, qn, a * pn + pm, a * qn + qm
    CONV.append((pn, qn))


def sw(j):
    s = {0: (1,), 1: (2,)}
    for k in range(2, j + 1):
        s[k] = s[k - 1] * CF[k] + s[k - 2]
    return list(s[j])


def rho_div(D, w):
    k, E, t = len(w), [0], 0
    for e in w:
        t += e; E.append(t)
    c = max(0, -min(E[:k]))
    return sum(3 ** (k - 1 - i) << (E[i] + c) for i in range(k)) % D == 0


print("== monomial count of the collapse vs number of moved seams ==")
for j in (5, 7):
    p, q = CONV[j]
    pp, qp = CONV[j - 1]
    D = (1 << p) - 3**q
    D1 = (1 << pp) - 3**qp
    w = sw(j)
    E = [0]
    for e in w:
        E.append(E[-1] + e)
    for r in (1, 2, 3, 4):
        # a defect on r distinct seams s_1<...<s_r with magnitudes d_i
        seams = tuple(range(1, r + 1))          # a representative support
        deltas = tuple(1 if i % 2 == 0 else -1 for i in range(r))
        # rho(w') - rho(w) = sum_i eps_i (2^{mu_i}-1) 2^{V_i} 3^{q-1-s_i}
        terms = []
        for s, d in zip(seams, deltas):
            mu = abs(d); eps = 1 if d > 0 else -1
            V = E[s] - (mu if d < 0 else 0)
            terms.append((eps * ((1 << mu) - 1), V, q - 1 - s))
        # the collapse: D' * (rho_j + sum) == wronskian + D' * sum  (mod D)
        # distinct (2-exp, 3-exp) pairs, plus the single Wronskian monomial
        pairs = {(V, B) for _, V, B in terms}
        print(f"j={j} r={r}: defect monomials with distinct exponent pairs = "
              f"{len(pairs)}, total collapse monomials = {1+len(pairs)}")

print("\n== letter-valid population by (seam count r, per-seam magnitude) ==")
for j in (5, 7):
    p, q = CONV[j]
    w = sw(j)
    for r, mu in ((1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (3, 1), (4, 1)):
        tot = valid = 0
        # take the first 4000 supports without listing all binom(q, r) of
        # them, which at j = 7, r = 4 is 358,200,540 tuples
        supports = comb(q, r)
        seamsets = islice(combinations(range(1, q + 1), r), 4000)
        for ss in seamsets:                      # bounded sample, reported
            for ds in product((mu, -mu), repeat=r):
                z = list(w)
                for s, d in zip(ss, ds):
                    raw = 0 if s == q else s
                    z[(raw - 1) % q] += d
                    z[raw] -= d
                tot += 1
                valid += all(e >= 1 for e in z)
        note = "" if supports <= 4000 \
            else f" (support sample: first 4000 of {supports})"
        print(f"j={j} r={r} mu={mu}: letter-valid {valid}/{tot}{note}")
