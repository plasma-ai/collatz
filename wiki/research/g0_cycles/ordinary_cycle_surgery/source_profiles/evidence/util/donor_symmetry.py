"""Exact donor symmetries, complements and first moments.

The small census covers every canonical positive nonconstant binary
word of lengths 2--12 with b>r and G>1; G=1 admits every donor."""

from __future__ import annotations

from math import gcd, comb
from itertools import product, combinations
from fractions import Fraction

from .core import require as need


def rho(e, g=3):
    R = B = 0
    for a in e:
        R = g * R + (1 << B)
        B += a
    return R


def source(e, g=3, c=1):
    D = (1 << sum(e)) - g ** len(e)
    R = rho(e, g)
    G = gcd(abs(D), R)
    need(D * c > 0, "positive sign")
    N = R
    xs = []
    for a in e:
        xs.append(Fraction(c * N, D))
        need((g * N + D) % (1 << a) == 0, "source numerator rows")
        N = (g * N + D) // (1 << a)
    need(N == R, "source closure")
    return D, G, xs


def setup(e):
    k = len(e)
    tw = [i for i, a in enumerate(e) if a == 2]
    aa = tuple(int(e[i] == 2 and e[(i + 1) % k] == 1) for i in tw)
    return tw, aa


def target(e, d):
    tw, aa = setup(e)
    out = list(e)
    for i, a, bit in zip(tw, aa, d):
        out[i] = 2 + a - bit
    need(sum(d) == sum(aa), "donor cardinality")
    need(sum(e) == sum(out) and min(out) > 0, "literal target")
    need(
        sum(a > 1 for a in e) - sum(a > 1 for a in out)
        == sum(bit and not a for a, bit in zip(aa, d)),
        "block loss",
    )
    return tuple(out)


def exact_words(e, cap=200000):
    D, G, xs = source(e)
    tw, aa = setup(e)
    b = len(tw)
    r = sum(aa)
    if comb(b, r) > cap:
        return None
    zero = []
    total = 0
    totalrho = 0
    for inds in combinations(range(b), r):
        inds = set(inds)
        d = tuple(int(j in inds) for j in range(b))
        f = target(e, d)
        N = rho(f)
        total += 1
        totalrho += N
        if N % G == 0:
            zero.append(
                dict(
                    d=list(d),
                    target=list(f),
                    rho=N,
                    loss=sum(x and not a for x, a in zip(d, aa)),
                )
            )
    need(total == comb(b, r), "complete donor count")
    # Direct first-moment formula from the cardinality-graded transfer.
    B = t = Aa = 0
    moment = Fraction(0)
    for i, a in enumerate(e):
        coeff = sum(
            Fraction(comb(t, j) * comb(b - t, r - j), 1 << j)
            for j in range(max(0, r - (b - t)), min(t, r) + 1)
        )
        moment += 3 ** (len(e) - 1 - i) * (1 << (B + Aa)) * coeff
        if a == 2:
            t += 1
            Aa += int(e[(i + 1) % len(e)] == 1)
        B += a
    need(moment == totalrho, "first moment binomial formula")
    return dict(
        source=list(e),
        delta=D,
        G=G,
        forcing=D // G,
        minimum=str(min(xs)),
        b=b,
        r=r,
        choices=total,
        zeros=zero,
        first_moment_mod_G=totalrho % G,
    )


def orbit_test(name, e, g=3, c=1):
    D, G, xs = source(e, g, c)
    tw, a = setup(e)
    b = len(tw)
    r = sum(a)
    if any(v not in (1, 2) for v in e):
        return dict(name=name, outside_binary=True)
    records = []
    seen = set()
    # Dihedral action on the donor slots, source word fixed.
    for reflected in (False, True):
        aa = a[::-1] if reflected else a
        for s in range(b):
            d = aa[s:] + aa[:s]
            if d in seen:
                continue
            seen.add(d)
            f = target(e, d)
            N = rho(f, g)
            if d != a:
                records.append(
                    dict(
                        shift=s,
                        reflected=reflected,
                        d=list(d),
                        target=list(f),
                        residue=N % G,
                        admitted=N % G == 0,
                        loss=sum(x and not y for x, y in zip(d, a)),
                    )
                )
    complement = None
    if b == 2 * r:
        d = tuple(1 - x for x in a)
        f = target(e, d)
        N = rho(f, g)
        complement = dict(target=list(f), rho=N, residue=N % G, admitted=N % G == 0)
    # Closed form sum rho over all choices, no large target enumeration.
    B = t = Aa = 0
    moment = Fraction(0)
    for i, v in enumerate(e):
        coeff = sum(
            Fraction(comb(t, j) * comb(b - t, r - j), 1 << j)
            for j in range(max(0, r - (b - t)), min(t, r) + 1)
        )
        moment += g ** (len(e) - 1 - i) * (1 << (B + Aa)) * coeff
        if v == 2:
            t += 1
            Aa += int(e[(i + 1) % len(e)] == 1)
        B += v
    need(moment.denominator == 1, "integral donor first moment")
    return dict(
        name=name,
        source=list(e),
        G=G,
        delta=D,
        b=b,
        r=r,
        dihedral_distinct=len(seen),
        dihedral_strict_admitted=sum(z["admitted"] for z in records),
        records=records,
        complement=complement,
        first_moment_mod_G=int(moment) % G,
    )


def run(fixtures, controls):
    tests = [orbit_test(n, tuple(fixtures[n])) for n in ("S1", "S2", "V7")]
    tests += [
        orbit_test(row["name"], tuple(row["word"]), row["g"], row["c"])
        for row in controls
    ]
    singletons = []
    complement_failures = []
    momentfails = []
    checked = 0
    candidates = 0
    # Complete canonical binary necklaces to K=12, positive, nonconstant, b>r.
    for K in range(2, 13):
        for e in product((1, 2), repeat=K):
            if len(set(e)) == 1 or (1 << sum(e)) <= 3**K:
                continue
            if e != min(e[i:] + e[:i] for i in range(K)):
                continue
            tw, a = setup(e)
            b = len(tw)
            r = sum(a)
            if b <= r:
                continue
            D = (1 << sum(e)) - 3**K
            G = gcd(D, rho(e))
            # G=1 has all targets admitted, cannot diagnose the admission claim.
            if G == 1:
                continue
            z = exact_words(e)
            checked += 1
            candidates += z["choices"]
            if len(z["zeros"]) == 1:
                singletons.append(z)
            if z["first_moment_mod_G"] and len(momentfails) < 4:
                momentfails.append(z)
            if b == 2 * r:
                f = target(e, tuple(1 - bit for bit in a))
                N = rho(f)
                if N % G and len(complement_failures) < 4:
                    complement_failures.append(
                        dict(
                            **z,
                            complement=list(f),
                            complement_rho=N,
                            complement_residue=N % G,
                        )
                    )
    out = dict(
        small=dict(
            necklaces=checked,
            candidates=candidates,
            singletons=singletons,
            complement_failures=complement_failures,
            moment_failures=momentfails,
        ),
        named=tests,
    )

    return out
