"""Minimum-anchor ternary decoder and affine-control gluing checks.

The decoder is a variant of the existing L895 mechanism, not exclusion.
"""
import json
from fractions import Fraction
from pathlib import Path

from .contexts import affine, future, joint_residue, orbit, past, require
from .boundaries import binade, integer_in


def minimum_decoder(w, q=3):
    _, xs = orbit(w, q, 1)
    i = min(range(len(w)), key=xs.__getitem__)
    w = future(w, i, len(w))
    x = xs[i]
    require(x >= 1, "positive integer comparison binade")
    E, C = affine(w, q, 1)
    require(q*C < len(w)*(1 << E), "minimum intercept B < K/q")
    m = 0
    while 2*q**(m+1) < len(w):
        m += 1
    lo, hi = binade(x)
    r, modulus = joint_residue(past(w, 0, m), w, q, 1)
    n = integer_in(r, modulus, lo, hi)
    require((n is not None) == (x.denominator == 1), "minimum decoder iff integrality")
    if n is not None:
        require(n == x, "decoder supplies the actual cycle minimum")
    return {"K": len(w), "E": E, "minimum_index": i, "past_depth": m,
            "candidate": n, "residue": r, "modulus": modulus,
            "interval": [str(lo), str(hi)]}


def cut_control(q, c, values):
    w = tuple(((q*x+c) & -(q*x+c)).bit_length()-1 for x in values)
    _, xs = orbit(w, q, c)
    intervals = [binade(x) for x in xs]
    m = 0
    while any((1 << (a+1))*q**m < hi-lo for a, (lo, hi) in zip(w, intervals)):
        m += 1
    reps = []
    for i, a in enumerate(w):
        lo, hi = intervals[i]
        L, U = intervals[(i+1) % len(w)]
        lo = max(lo, ((1 << a)*L-c)/q)
        hi = min(hi, ((1 << a)*U-c)/q)
        r, modulus = joint_residue(past(w, i, m), future(w, i, 2), q, c)
        n = integer_in(r, modulus, lo, hi)
        require(n is not None, "ordinary control remains inhabited")
        reps.append(n)
    require(reps == list(values), "control representatives are exact states")
    require(all((q*n+c) == (1 << a)*reps[(i+1) % len(w)]
                for i, (n, a) in enumerate(zip(reps, w))), "control edges glue")
    return {"q": q, "c": c, "states": values, "depth": m}


def first_crossing_test():
    """First test only: the known unbounded stopping-time premise stays open."""
    checked, longest = 0, 0
    for n in range(3, 200001, 2):
        x, power, E = n, 1, 0
        for k in range(1, 2001):
            if x % 2:
                x, power = (3*x+1)//2, 3*power
            else:
                x //= 2
            E += 1
            if power < 1 << E:
                require(x < n, "finite first-coefficient crossing descends")
                checked += 1
                longest = max(longest, k)
                break
        else:
            raise ArithmeticError("unresolved finite prefix; no silent cutoff")
    return {"odd_starts": checked, "interval": [3, 200000], "largest_shortcut_prefix_length": longest}


def run():
    raw = json.loads((Path(__file__).resolve().parent.parent/"assets/context_words.json").read_text())
    words = {**raw["generic"], **raw["comparison"], "shadow": raw["shadow"]}
    result = {"minimum_decoder": {k: minimum_decoder(tuple(w)) for k, w in words.items()},
              "controls": [], "first_crossing_finite_test": first_crossing_test()}
    for q, c, values in ((3, 1, (1,)), (3, -1, (5, 7)),
                          (3, -1, (17, 25, 37, 55, 41, 61, 91)),
                          (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27))):
        result["controls"].append(cut_control(q, c, values))
        if c == 1:
            w = tuple(((q*x+c) & -(q*x+c)).bit_length()-1 for x in values)
            result["minimum_decoder"][str(values)] = minimum_decoder(w, q)
    return result
