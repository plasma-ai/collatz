"""Exact source-first block trace, decoder, and correlated-carry first tests.

No target word is an input to trace_tests. Its only target candidates are
decoded from the averaged source block numerators and three-valued carries.
This is a finite mechanism test, not an ordinary-source existence theorem.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def numerator(w, m):
    n, s = 0, 0
    for i, a in enumerate(w):
        n += m ** (len(w) - 1 - i) * 2**s
        s += a
    return n


def phases(w, m=3, b=1):
    D = 2 ** sum(w) - m ** len(w)
    x = F(b * numerator(w, m), D)
    xs = []
    for a in w:
        xs.append(x)
        x = (m * x + b) / 2**a
        require(x.numerator % 2 and x.denominator % 2, "nonliteral phase")
    require(x == xs[0], "source seam")
    return tuple(xs)


def primitive(w):
    return next(k for k in range(1, len(w) + 1)
                if len(w) % k == 0 and w == w[:k] * (len(w) // k))


def decode(C, k, a, m):
    """Recognize a block carry through exactly k actual rational odd steps."""
    if C.denominator != 1 or C.numerator % 2 == 0:
        return None
    D = 2**a - m**k
    y = F(C, D)
    start, w = y, []
    for _ in range(k):
        z = m * y + 1
        if z == 0 or z.denominator % 2 == 0:
            return None
        e = 0
        while z.numerator % 2 == 0:
            z /= 2
            e += 1
        if e == 0:
            return None
        w.append(e)
        y = z
    if y == start and sum(w) == a:
        require(numerator(w, m) == C, "decoder numerator")
        return tuple(w)
    return None


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def trace_tests(name, w, m=3, b=1):
    w = tuple(w)
    K, A, K_primitive = len(w), sum(w), primitive(w)
    source = phases(w, m, b)
    q = source[0].denominator
    records, balanced = [], 0
    for d in divisors(gcd(K, A)):
        if d == 1:
            continue
        k, a = K // d, A // d
        for root in range(K):
            wr = w[root:] + w[:root]
            blocks = tuple(wr[j*k:(j+1)*k] for j in range(d))
            if any(sum(u) != a for u in blocks):
                continue
            balanced += 1
            xs = source[root:] + source[:root]
            C = tuple(numerator(u, m) for u in blocks)
            boundary = tuple(xs[j*k] for j in range(d))
            spread = max(C) - min(C)
            threshold = 2 * (2**a + m**k)
            if K_primitive == K:
                order = sorted(range(d), key=boundary.__getitem__)
                inversions = [(i, j) for i, j in zip(order, order[1:])
                              if boundary[(i+1) % d] > boundary[(j+1) % d]]
                require(inversions, "nonidentity permutation has an order inversion")
                require(abs(b)*q*spread >= threshold, "integer-grid spread bound")
            for r in divisors(d):
                if r == d:
                    continue
                n = d // r
                B = tuple(sum((F(C[i+t*r], n) for t in range(n)), F(0))
                          for i in range(r))
                Y = tuple(sum((xs[(i+t*r)*k] / n for t in range(n)), F(0))
                          for i in range(r))
                for i in range(r):
                    require(2**a * Y[(i+1) % r] == m**k * Y[i] + b*B[i],
                            "trace row")
                candidates = [(0,) * r]
                candidates += [(e,) * r for e in (-1, 1)]
                candidates += [e for e in product((-1, 0, 1), repeat=r)
                               if len(set(e)) > 1]
                attempts = []
                for e in candidates:
                    corrected = tuple(B[i] + 2**a * e[(i+1) % r] - m**k * e[i]
                                      for i in range(r))
                    decoded = tuple(decode(z, k, a, m) for z in corrected)
                    if any(z is None for z in decoded):
                        attempts.append(dict(e=e, decoded=False))
                        continue
                    v = sum(decoded, ())
                    target = phases(v, m, b)
                    require(all(target[i*k] == Y[i] + b*e[i] for i in range(r)),
                            "corrected trace actual value")
                    Dt = abs(2 ** (r*a) - m ** (r*k))
                    qt = target[0].denominator
                    require((n*q) % qt == 0 and Dt % qt == 0, "full conductor bound")
                    admitted = q % qt == 0
                    if gcd(n, Dt) == 1:
                        require(admitted, "unit trace multiplicity admission")
                    if q == 1 and gcd(n, Dt) == 1:
                        require(qt == 1, "ordinary source transfer")
                        full_target = v * n
                        require((b*numerator(full_target, m)) %
                                abs(2**A-m**K) == 0, "full original determinant")
                    lower = primitive(v) < K_primitive
                    attempts.append(dict(e=e, decoded=True, word=v,
                                         values=list(map(str, target)),
                                         q_target=qt, admitted=admitted,
                                         lower_original_period=lower))
                records.append(dict(root=root, d=d, k=k, a=a, r=r, n=n,
                                    C=C, B=list(map(str, B)), Y=list(map(str, Y)),
                                    boundary=list(map(str, boundary)),
                                    carry_spread=spread, unit_spread_threshold=threshold,
                                    multiplicity_unit=gcd(n, 2**(r*a)-m**(r*k)) == 1,
                                    attempts=attempts))
    successes = [t for row in records for t in row["attempts"] if t["decoded"]]
    return dict(name=name, m=m, b=b, word=w, K_primitive=K_primitive,
                q_source=q, balanced_rootings=balanced,
                decoded=len(successes), admitted=sum(t["admitted"] for t in successes),
                records=records)


def arc_check(w, m, b, arcs):
    x = phases(w, m, b)
    K = len(w)
    blocks = [tuple(w[(i+j) % K] for j in range(length)) for i, length in arcs]
    v = sum(blocks, ())
    M, prefix, remaining = F(0), 0, len(v)
    for s, ((i, length), block) in enumerate(zip(arcs, blocks)):
        remaining -= length
        prefix += sum(block)
        nxt = arcs[(s+1) % len(arcs)][0]
        delta = x[(i+length) % K] - x[nxt]
        M += m**remaining * 2**prefix * delta
    D = 2**sum(v) - m**len(v)
    y = phases(v, m, b)[0]
    require(y == x[arcs[0][0]] + M/D, "arc identity")
    return dict(source=w, m=m, b=b, arcs=arcs, target=v, M=str(M), D=D, y=str(y))



def run(cases):
    out = [trace_tests(c["name"], c["word"], c["m"], c["b"]) for c in cases]
    arcs = [arc_check(c["word"], c["m"], c["b"],
                      [(0, 1), (len(c["word"])-1, 1), (1, 1)])
            for c in cases if len(c["word"]) >= 3]
    v = (1, 2, 3, 2)
    D, N = 2**sum(v)-3**len(v), numerator(v, 3)
    tau = (5*N*pow(2**sum(v), -1, 25)) % 25
    require(tau != 0 and D % 25 == 0, "prime-power counterexample")
    return dict(traces=out, arcs=arcs,
                prime_power=dict(word=v, D=D, N=N, forcing=5, modulus=25,
                                 tau=tau, target=str(phases(v, 3, 5)[0])))
