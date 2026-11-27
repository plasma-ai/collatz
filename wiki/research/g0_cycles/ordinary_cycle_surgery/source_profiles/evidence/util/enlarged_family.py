"""Complete K=17,A=27 binary-source census with explicit target witnesses.

Every source rotation class is checked. For each G>1 source, target
search stops at the first admitted nonidentity positive composition;
the program does not claim complete target enumeration for each source."""

from __future__ import annotations

from itertools import combinations
from collections import Counter
from math import gcd, comb
from . import donor_symmetry as p



def run():
    K = 17
    b = 10
    D = (1 << 27) - 3**17
    rows = []
    hist = Counter()
    for indices in combinations(range(K), b):
        indices = set(indices)
        e = tuple(2 if i in indices else 1 for i in range(K))
        if e != min(e[i:] + e[:i] for i in range(K)):
            continue
        R = p.rho(e)
        G = gcd(D, R)
        hist[G] += 1
        N = R
        mn = R
        for a in e:
            p.need((3 * N + D) % (1 << a) == 0, "source exact row")
            N = (3 * N + D) // (1 << a)
            mn = min(mn, N)
        p.need(N == R, "source closure")
        rows.append(dict(source=list(e), G=G, rho=R, min_rho=mn))
    p.need(len(rows) == comb(17, 10) // 17, "complete prime-length source necklaces")
    rows.sort(key=lambda z: (-z["G"], z["source"]))

    def compositions(e, G):
        # Direct literal full-word prefix recursion, exact residue.
        tw_remaining = [sum(v == 2 for v in e[i:]) for i in range(len(e) + 1)]

        def walk(i, total, rho, q, word):
            if i == len(e):
                p.need(total == 0, "full source-two sum exhausted")
                yield tuple(word), rho
                return
            if e[i] == 1:
                yield from walk(i + 1, total, (3 * rho + q) % G, 2 * q % G, word + [1])
                return
            left = tw_remaining[i + 1]
            values = range(1, total - left + 1) if left else [total]
            for x in values:
                yield from walk(
                    i + 1,
                    total - x,
                    (3 * rho + q) % G,
                    pow(2, x, G) * q % G,
                    word + [x],
                )

        yield from walk(0, 2 * b, 0, 1, [])

    examined = 0
    targets = 0
    singleton = None
    tested = []
    for z in rows:
        if z["G"] == 1:
            continue
        e = tuple(z["source"])
        G = z["G"]
        count = 0
        hit = None
        for f, Rmod in compositions(e, G):
            count += 1
            targets += 1
            if f != e and Rmod == 0:
                R = p.rho(f)
                p.need(R % G == 0, "whole numerator agrees")
                N = R
                for exponent in f:
                    p.need(
                        N > 0 and N % G == 0 and (N // G) % 2 == 1,
                        "positive odd integral target phase",
                    )
                    p.need(
                        (3 * N + D) % (1 << exponent) == 0, "target exact valuation row"
                    )
                    N = (3 * N + D) // (1 << exponent)
                p.need(N == R, "target all-phase closure")
                hit = dict(
                    target=list(f),
                    rho=R,
                    loss=sum(x == 1 for x, a in zip(f, e) if a == 2),
                    support=sum(x != a for x, a in zip(f, e)),
                )
                break
        examined += 1
        if hit is None:
            p.need(
                count == comb(2 * b - 1, b - 1),
                "complete one-preserving composition family",
            )
            singleton = dict(
                **z,
                forcing=D // G,
                minimum=str(p.Fraction(z["min_rho"], D)),
                choices=count,
            )
            tested.append(dict(source=z["source"], G=G, tested=count, hit=None))
            break
        tested.append(dict(source=z["source"], G=G, tested=count, hit=hit))
    out = dict(
        K=K,
        A=27,
        delta=D,
        source_necklaces=len(rows),
        gcd_histogram=dict(hist),
        highest_G=rows[0]["G"],
        maximal_sources=[z for z in rows if z["G"] == rows[0]["G"]],
        guarded_sources=sum(z["min_rho"] > 33 * D for z in rows),
        nonunit_sources_examined=examined,
        target_words_examined=targets,
        full_family_size=comb(2 * b - 1, b - 1),
        singleton=singleton,
        tests=tested,
    )
    return out
