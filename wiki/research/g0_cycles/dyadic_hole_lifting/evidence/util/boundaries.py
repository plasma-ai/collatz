"""Exact transport of absolute cylinders and guarded hole-boundary gluing.

The finite examples test the formulas and suggested weaker suppliers.
They do not prove uniform cycle exclusion. All guards survive python -O.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from .contexts import (affine, future, joint_residue, orbit, past, require)


def ceil(x):
    return -((-x.numerator)//x.denominator)


def integer_in(r, modulus, lo, hi):
    n = ceil(lo)
    n += (r-n) % modulus
    return n if n < hi else None


def odd_past_residue(word, q=3, c=1):
    E, C = affine(word, q, c)
    M = q**len(word)
    r = C*pow(1 << E, -1, M) % M if M > 1 else 0
    if r % 2 == 0:
        r += M
    return r, 2*M


def transport(p, f, lo, hi, q=3, c=1):
    """Exact bijection, including first integer and the actual interval."""
    A, C = affine(f, q, c)
    r, M = joint_residue(p, f, q, c)
    s, N = odd_past_residue(tuple(p)+tuple(f), q, c)
    numerator = q**len(f)*r+C
    require(numerator % (1 << A) == 0, "whole entrance class maps to integers")
    mapped = numerator >> A
    require(mapped % N == s, "transported absolute residue, not just differences")
    require(q**len(f)*M == (1 << A)*N, "lattice spacings match exactly")
    lower = (q**len(f)*lo+C)/(1 << A)
    upper = (q**len(f)*hi+C)/(1 << A)
    x = integer_in(r, M, lo, hi)
    y = integer_in(s, N, lower, upper)
    require((x is None) == (y is None), "inhabitation equivalence with transported guards")
    if x is not None:
        require((q**len(f)*x+C) == (1 << A)*y, "first ordinary integer also transports")
        z = x
        for a in f:
            n = q*z+c
            require(n % (1 << a) == 0 and (n >> a) % 2 == 1, "each literal valuation")
            z = n >> a
        require(z == y, "literal path equals affine image")
    return {"source_residue": r, "source_modulus": M,
            "source_interval": [str(lo), str(hi)], "source_integer": x,
            "target_residue": s, "target_modulus": N,
            "target_interval": [str(lower), str(upper)], "target_integer": y}


def binade(x):
    require(x >= 1, "positive integer-domain test")
    U = 1 << (x.numerator//x.denominator).bit_length()
    return Fraction(U//2), Fraction(U)


def is_hole(x, b, a):
    return b <= x < 2*b and a == 1 and 3*x+1 >= 4*b


def guarded_domain(w, xs, i, k, H):
    """One connected guard cell, with every intermediate dyadic interval.

The source and target are old holes; no internal old hole is allowed.
The complete outgoing word plus the target's next exponent 1 imposes
all literal valuations, including the target's hole congruence mod four.
"""
    b = 1 << H
    Jlo, Jhi = Fraction(4*b-1, 3), Fraction(2*b)
    lo, hi = Jlo, Jhi
    A = C = 0
    for j in range(k+1):
        ix = (i+j) % len(w)
        if j in (0, k):
            L, U = Jlo, Jhi
            require(is_hole(xs[ix], b, w[ix]), "boundary is a rational hole")
        else:
            require(not is_hole(xs[ix], b, w[ix]), "literal first-return interior")
            L, U = binade(xs[ix])
            U = min(U, 4*b)
            if w[ix] == 1 and xs[ix] < Jlo:
                U = min(U, Jlo)
        lo = max(lo, ((1 << A)*L-C)/3**j)
        hi = min(hi, ((1 << A)*U-C)/3**j)
        if j < k:
            C = 3*C+(1 << A)
            A += w[ix]
    require(lo <= xs[i] < hi, "rational source remains inside full guard cell")
    return lo, hi


def literal_return(n, block, H):
    b, x = 1 << H, n
    require(is_hole(x, b, ((3*x+1) & -(3*x+1)).bit_length()-1), "integer source hole")
    for j, a in enumerate(block):
        t = 3*x+1
        require(t % (1 << a) == 0 and (t >> a) % 2 == 1, "integer path literal")
        x = t >> a
        require(1 <= x < 4*b, "integer path within actual height")
        aa = ((3*x+1) & -(3*x+1)).bit_length()-1
        require(is_hole(x, b, aa) == (j+1 == len(block)), "integer first return, no skipped hole")
    return x


def boundary_tests(w):
    _, xs = orbit(w)
    H = (max(xs).numerator//max(xs).denominator).bit_length()-2
    if H < 0:
        return {"holes": 0}
    b = 1 << H
    cuts = [i for i in range(len(w)) if is_hole(xs[i], b, w[i])]
    if not cuts:
        return {"H": H, "holes": 0, "boundary_case": "all new odd"}
    mstar = 0
    while 12*3**mstar < 2*b+1:
        mstar += 1
    rows = []
    for i, j in zip(cuts, cuts[1:]+[cuts[0]+len(w)]):
        k = j-i
        lo, hi = guarded_domain(w, xs, i, k, H)
        rows.append((i, k, lo, hi))
    levels = []
    for m in range(mstar+1):
        bad = []
        candidates, endpoints = [], []
        domains = []
        for j, (i, k, lo, hi) in enumerate(rows):
            p, f = past(w, i, m), future(w, i, k+1)
            cert = transport(p, f, lo, hi)
            domains.append((cert["source_residue"], cert["source_modulus"], lo, hi))
            n = cert["source_integer"]
            candidates.append(n)
            if n is None:
                bad.append({"cut": j, "i": i, "k": k, **cert})
                endpoints.append(None)
            else:
                endpoints.append(literal_return(n, f[:-1], H))
        ordered = sorted(range(len(rows)), key=lambda j: xs[rows[j][0]])
        selected = [None]*len(rows)
        previous, failure = 0, None
        for rank, j in enumerate(ordered):
            r, modulus, lo, hi = domains[j]
            y = integer_in(r, modulus, max(lo, Fraction(previous+1)), hi)
            if y is None:
                failure = {"rank": rank, "cut": j, "previous": previous}
                break
            selected[j] = y
            previous = y
        ordered_ends = []
        if failure is None:
            for (i, k, _, _), n in zip(rows, selected):
                ordered_ends.append(literal_return(n, future(w, i, k), H))
        levels.append({"past_depth": m, "empty": len(bad), "first_empty": bad[:1],
                       "candidates": candidates, "endpoints": endpoints,
                       "ordered_matching": failure is None, "order_failure": failure,
                       "ordered_candidates": selected, "ordered_endpoints": ordered_ends})
        if m == mstar and not bad:
            require(endpoints == candidates[1:]+candidates[:1], "guarded boundary gluing")
            require(all(xs[i] == n for (i, _, _, _), n in zip(rows, candidates)),
                    "unique rational orbit recovered")
    require(bool(levels[-1]["empty"]) != all(x.denominator == 1 for x in xs),
            "boundary gluing equivalent to integrality at sufficient depth")
    return {"H": H, "holes": len(cuts), "sufficient_past_depth": mstar,
            "width": str(Fraction(2*b+1, 3)),
            "least_guard_width": str(min(hi-lo for _, _, lo, hi in rows)),
            "maximum_return_length": max(k for _, k, _, _ in rows),
            "first_failing_depth": next((r["past_depth"] for r in levels if r["empty"]), None),
            "levels": levels}


def run():
    inputs = json.loads((Path(__file__).resolve().parent.parent/"assets/context_words.json").read_text())
    result = {"transport_cases": 0, "boundaries": {}, "controls": []}
    words = {**inputs["generic"], **inputs["comparison"], "shadow": inputs["shadow"],
             "changing_drop": (1, 12)+(1,)*17+(1, 14)+(1,)*20}
    for key, raw in words.items():
        w = tuple(raw)
        _, xs = orbit(w)
        for i, x in enumerate(xs):
            lo, hi = binade(x)
            transport(past(w, i, i % 9), future(w, i, i % 7+1), lo, hi)
            result["transport_cases"] += 1
        result["boundaries"][key] = boundary_tests(w)
    for q, c, integers in ((3, 1, (1,)), (3, -1, (5, 7)),
                           (3, -1, (17, 25, 37, 55, 41, 61, 91)),
                           (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27))):
        w = tuple(((q*x+c) & -(q*x+c)).bit_length()-1 for x in integers)
        _, xs = orbit(w, q, c)
        for i, x in enumerate(xs):
            lo, hi = binade(x)
            cert = transport(past(w, i, 12), future(w, i, 10), lo, hi, q, c)
            require(cert["source_integer"] == x and cert["target_integer"] == xs[(i+10) % len(w)],
                    "actual control orbit preserved")
            result["transport_cases"] += 1
        result["controls"].append({"q": q, "c": c, "states": integers})
    return result
