"""Explicitly bounded exact searches, with no inference outside their domains."""

from fractions import Fraction as F
from math import gcd
from sympy import integer_nthroot
from .common import require, support


def row(x, m, c):
    y = m * x + c
    a = 0
    while y % 2 == 0:
        y //= 2
        a += 1
    return y, a


def rotate(C):
    j = C.index(min(C))
    return tuple(C[j:] + C[:j])


def find_cycles(m, c, ceiling=10**14, starts=2500, steps=2000):
    done = set()
    found = set()
    for start in range(1, starts + 1, 2):
        if start in done:
            continue
        seen = {}
        path = []
        x = start
        while x not in seen and x not in done and x <= ceiling and len(path) < steps:
            seen[x] = len(path)
            path.append(x)
            x, a = row(x, m, c)
        if x in seen:
            found.add(rotate(path[seen[x] :]))
        done.update(path)
    return sorted(found)


def fixed_word(exponents, m, c):
    C = 0
    B = 0
    for a in exponents:
        C = m * C + c * 2**B
        B += a
    D = 2**B - m ** len(exponents)
    require(D != 0, 'zero word conductor')
    x = F(C, D)
    states = []
    for a in exponents:
        states.append(x)
        x = (m * x + c) / 2**a
    require(x == states[0], 'rational word closure')
    return states, D


def proper_contractions(C, m, c):
    ans = []
    k = len(C)
    for i, n in enumerate(C):
        for j, t in enumerate(C):
            if i == j:
                continue
            g = gcd(n, t)
            if g == 1:
                continue
            x, y = n // g, t // g
            z, a = row(x, m, c)
            if z != y:
                continue
            # Closing raw cycle: contract i->j, then take original edges j->...->i.
            idx = [i]
            q = j
            while q != i:
                idx.append(q)
                q = (q + 1) % k
            raw = [C[q] for q in idx]
            ee = [a] + [row(C[q], m, c)[1] for q in idx[1:]]
            gg = [g] + [1] * (len(idx) - 1)
            require(
                all(
                    m * n + c * h == 2**e * t
                    for n, h, e, t in zip(raw, gg, ee, raw[1:] + raw[:1])
                ),
                'raw offset cycle',
            )
            new, D = fixed_word(ee, m, c)
            require(
                all(F(0) < x < n for x, n in zip(new, raw)),
                'strict homogenization descent',
            )
            sourceS = support([F(m * n) for n in C] + [F(2)])
            newS = support([m * x for x in new] + [F(2)])
            ans.append(
                dict(
                    source=list(C),
                    m=m,
                    c=c,
                    i=i,
                    j=j,
                    g=g,
                    contracted=[x, a, y],
                    raw_states=raw,
                    exponents=ee,
                    normalizers=gg,
                    conductor=D,
                    unit_states=list(map(str, new)),
                    integer=all(x.denominator == 1 for x in new),
                    source_support=sourceS,
                    new_support=newS,
                    escaping_primes=sorted(set(newS) - set(sourceS)),
                )
            )
    return ans


def run_orbits():
    out = {}
    hits = []
    for m in range(3, 32, 2):
        for c in [1, -1]:
            cycles = find_cycles(m, c)
            cases = []
            for C in cycles:
                rr = [row(n, m, c) for n in C]
                require(
                    [y for y, a in rr] == list(C[1:] + C[:1]), 'source literal closure'
                )
                if len(C) > 50:
                    continue
                cases.extend(proper_contractions(C, m, c))
            out[f'{m}:{c}'] = dict(cycles=[list(C) for C in cycles], contractions=cases)
            hits.extend(cases)
            print(
                m,
                c,
                'cycles',
                len(cycles),
                'proper contractions',
                len(cases),
                flush=True,
            )
    summary = dict(
        total_contractions=len(hits),
        integer=sum(x['integer'] for x in hits),
        support_preserving=sum(not x['escaping_primes'] for x in hits),
    )
    print('SUMMARY', summary, flush=True)
    for case in hits[:10]:
        print('EXAMPLE', case, flush=True)
    return dict(
        bounds=dict(
            m_max=31,
            start_max=2500,
            height_max=10**14,
            step_max=2000,
            cycle_length_max=50,
        ),
        summary=summary,
        results=out,
    )


def words(total, k, prefix=()):
    if k == 1:
        yield prefix + (total,)
    else:
        for a in range(1, total - k + 2):
            yield from words(total - a, k - 1, prefix + (a,))


def run_words():
    limits = {4: 36, 5: 28, 6: 26, 7: 24, 8: 22}
    cycles = {}
    count = 0
    hits = []
    for k, Amax in limits.items():
        for A in range(k, Amax + 1):
            root, exact = integer_nthroot(2**A, k)
            choices = (
                [(root - 1, 1), (root + 1, -1)]
                if exact
                else [(root, 1), (root + 1, -1)]
            )
            for m, c in choices:
                if m < 3 or m % 2 == 0:
                    continue
                D = 2**A - m**k
                for aa in words(A, k):
                    count += 1
                    # Keep one exponent rotation. Reject repeated shorter words.
                    if aa != min(aa[j:] + aa[:j] for j in range(k)):
                        continue
                    if any(k % d == 0 and aa == aa[:d] * (k // d) for d in range(1, k)):
                        continue
                    C = 0
                    B = 0
                    for a in aa:
                        C = m * C + 2**B
                        B += a
                    if C % abs(D):
                        continue
                    n = c * C // D
                    if n <= 0:
                        continue
                    st = []
                    x = n
                    for a in aa:
                        st.append(x)
                        x, b = row(x, m, c)
                        if a != b:
                            raise ValueError('word valuation mismatch')
                    if x != n:
                        raise ValueError('cycle mismatch')
                    key = (m, c, rotate(st))
                    if key in cycles:
                        continue
                    rs = proper_contractions(key[2], m, c)
                    cycles[key] = dict(
                        m=m, c=c, states=list(key[2]), word=list(aa), contractions=rs
                    )
                    if rs:
                        hits.extend(rs)
                        print('HIT', rs, flush=True)
        print(
            'k',
            k,
            'words',
            count,
            'cycles',
            len(cycles),
            'proper',
            len(hits),
            flush=True,
        )
    return dict(
        limits=limits, words=count, cycles=list(cycles.values()), contractions=hits
    )
