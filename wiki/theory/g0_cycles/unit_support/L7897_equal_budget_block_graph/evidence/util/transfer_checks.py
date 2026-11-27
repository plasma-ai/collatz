"""Exact transfer identities, offset counterexamples and modular repairs.

No external theorem, cycle census, or unit-cycle existence assumption is used.
The owning evidence entry point collects the results in ignored output.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd


def require(ok, value=None):
    if not ok:
        raise AssertionError(value)


def data(word, m=3):
    c = e = 0
    for a in word:
        c = m * c + (1 << e)
        e += a
    return (c, (1 << e) - m ** len(word))


def states(word, q=1, m=3):
    c, d = data(word, m)
    x = Fraction(q * c, d)
    result = []
    for a in word:
        result.append(x)
        x = (m * x + q) / (1 << a)
    require(x == result[0], (word, q, m))
    return result


def literal(word, q=1, m=3):
    xs = states(word, q, m)
    require(all((x.denominator == 1 and x > 0 and x.numerator % 2 for x in xs)))
    return [int(x) for x in xs]


def canonical(word):
    return min((word[i:] + word[:i] for i in range(len(word))))


def prime_factors(n):
    n = abs(n)
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        result.append(n)
    return result


def orbit(start, q):
    x = start
    path, word, seen = ([], [], {})
    for _ in range(10000):
        if x in seen:
            j = seen[x]
            return (path, word, j)
        seen[x] = len(path)
        path.append(x)
        z = 3 * x + q
        a = (z & -z).bit_length() - 1
        word.append(a)
        x = z >> a
    raise AssertionError((start, q, 'unsettled bounded test'))


def offset_counterexample():
    q = 115
    certificates = []
    for start in range(1, 24, 2):
        path, word, j = orbit(start, q)
        k, a = (len(word) - j, sum(word[j:]))
        require(a <= 3 * k)
        require(literal(tuple(word[j:]), q) == path[j:])
        certificates.append(dict(start=start, path=path, word=word, loop_start=j))
    require(literal((3,), q) == [23])
    require(literal((3, 2), q) == [55, 35])
    return dict(
        q=q,
        source_word=[3],
        source=[23],
        padded_word=[3, 2],
        padded=[55, 35],
        certificates=certificates,
        rationale='mean >=3 implies minimum <=q/(8-3)=23',
    )


def exchange_counterexample():
    blocks = tuple((w for w in product(range(1, 4), repeat=3) if sum(w) == 5))
    tested = 0
    candidates = []
    for p, q, r, s in product(blocks, repeat=4):
        if q == s:
            continue
        w, v = (p + q + r + s, p + s + r + q)
        if canonical(w) == canonical(v):
            continue
        c, d = data(w)
        cv, dv = data(v)
        cq, _ = data(q)
        cs, _ = data(s)
        _, dqr = data(q + r)
        require(d == dv and c - cv == -(1 << sum(p)) * (cq - cs) * dqr)
        common = gcd(d, gcd(c, cv))
        offset = d // common
        reduced = d // gcd(d, offset)
        tested += 1
        if reduced > 1:
            candidates.append((offset, -reduced, w, v, (p, q, r, s)))
    require(candidates)
    offset, negred, w, v, blocks = min(candidates)
    c, d = data(w)
    cv, _ = data(v)
    xs, ys = (literal(w, offset), literal(v, offset))
    return dict(
        tested=tested,
        hits=len(candidates),
        q=offset,
        reduced=-negred,
        word=w,
        exchange=v,
        blocks=blocks,
        C=c,
        C_exchange=cv,
        D=d,
        source=xs,
        target=ys,
        source_support=sorted(set((p for n in xs for p in prime_factors(n)))),
        target_support=sorted(set((p for n in ys for p in prime_factors(n)))),
    )


def multiplicative_order(a, mod):
    require(gcd(a, mod) == 1)
    z = 1
    for n in range(1, mod + 1):
        z = z * a % mod
        if z == 1:
            return n
    raise AssertionError((a, mod))


def conductor_overlap():
    w = (1, 1, 1, 4)
    c, d = data(w)
    require(d == 47)
    b = multiplicative_order(4 * pow(3, -1, d) % d, d)
    require(pow(4, b, d) == pow(3, b, d))
    records = []
    for t in (1, 10, 100, 100000000):
        length = t * len(w) + b
        require((pow(2, t * sum(w) + 2 * b, d) - pow(3, length, d)) % d == 0)
        records.append(
            dict(
                t=t,
                B=b,
                length=length,
                seed_fraction=str(Fraction(b, length)),
                all_old_conductor_captured=True,
            )
        )
    u = (1, 2, 2, 2, 2, 1)
    qu = 59
    cu, du = data(u)
    require(qu * cu % du == 0)
    modulus = 5
    modulus_tests = []
    for arrangement in (('F', 'P', 'F', 'P', 'P', 'P'), ('P', 'P', 'F', 'P', 'F', 'P')):
        word = sum((u if label == 'F' else (2,) for label in arrangement), ())
        c2, d2 = data(word)
        require(d2 % modulus == 0 and qu * c2 % modulus == 0)
        reduced_d = d2 // gcd(d2, qu * c2)
        modulus_tests.append(
            dict(blocks=arrangement, D=d2, qC=qu * c2, reduced_denominator=reduced_d)
        )
    return dict(
        rational_word=w,
        D=d,
        B=b,
        repetition_tests=records,
        offset_source_word=u,
        q=qu,
        source=literal(u, qu),
        modulus=modulus,
        cancellation_tests=modulus_tests,
    )


def required_controls():
    controls = [
        ('T1', 3, 1, (2,)),
        ('M5', 3, -1, (1, 2)),
        ('M17', 3, -1, (1, 1, 1, 2, 1, 1, 4)),
        ('F13', 5, 1, (1, 1, 5)),
        ('F17', 5, 1, (1, 3, 3)),
        ('R47', 3, 1, (1, 1, 1, 4)),
        ('O47', 3, 47, (1, 1, 1, 4)),
    ]
    rows = []
    for name, m, q, w in controls:
        xs = states(w, q, m)
        for i, a in enumerate(w):
            require(m * xs[i] + q == (1 << a) * xs[(i + 1) % len(w)])
        if name != 'R47':
            literal(w, q, m)
        rows.append(dict(name=name, m=m, q=q, word=w, states=list(map(str, xs))))
    return rows


def repetition_deficit():
    w = (1, 1, 1, 4)
    c, d = data(w)
    x, y = (1 << sum(w), 3 ** len(w))

    def val(n, p):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v

    rows = []
    for exponent in range(3):
        repetitions = 47**exponent
        dd = x**repetitions - y**repetitions
        require(dd % d == 0)
        cc = c * (dd // d)
        require(Fraction(cc, dd) == Fraction(65, 47))
        require(val(cc, 47) == exponent and val(dd, 47) == exponent + 1)
        rows.append(
            dict(
                repetitions=repetitions,
                numerator_valuation=val(cc, 47),
                conductor_valuation=val(dd, 47),
                normalized_valuation=-1,
                fixed_point='65/47',
            )
        )
    return rows


def run():
    results = dict(
        controls=required_controls(),
        offset_counterexample=offset_counterexample(),
        exchange_counterexample=exchange_counterexample(),
        conductor_overlap=conductor_overlap(),
        repetition_deficit=repetition_deficit(),
    )
    return results
