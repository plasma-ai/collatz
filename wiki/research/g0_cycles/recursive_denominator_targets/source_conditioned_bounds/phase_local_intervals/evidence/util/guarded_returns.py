"""Replay the fixed guarded return failure and its same-source full-gcd repair.

Called by evidence/main.py. Exact literal source and seed pairs are sufficient
inputs; no discovery search or cached output is read.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd


def require(ok, why):
    if not ok:
        raise RuntimeError(why)


def numerator(word, multiplier=3):
    n = a = 0
    for e in word:
        n = multiplier * n + (1 << a)
        a += e
    return n


def step(x, c, multiplier=3):
    z = multiplier * x + c
    require(z != 0, "zero numerator")
    a = 0
    while z % 2 == 0:
        z //= 2
        a += 1
    return z, a


def orbit(x, c, multiplier=3, limit=2048):
    seen, states, word = {}, [], []
    while x not in seen and len(states) < limit:
        seen[x] = len(states)
        states.append(x)
        x, a = step(x, c, multiplier)
        word.append(a)
    if x not in seen:
        return {"kind": "unfinished", "steps": len(states)}
    j = seen[x]
    cycle, loop = states[j:], word[j:]
    return {
        "kind": "return", "transient": j, "states": states + [x],
        "word": word, "loop": loop,
        "rank": [sum(loop) - len(loop), sum(e > 1 for e in loop), min(cycle)],
    }


def source(word):
    d = (1 << sum(word)) - 3 ** len(word)
    n = numerator(word)
    g = gcd(n, d)
    c = d // g
    require(c > 0, "nonpositive conductor")
    states, x = [], n // g
    for e in word:
        states.append(x)
        x, a = step(x, c)
        require(a == e, "source valuation")
    require(x == states[0], "source closure")
    require(len(set(states)) == len(word), "nonprimitive source")
    return d, n, g, c, states


def strip23(n):
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def replay():
    result = {}
    for letters, seed, expected in [("113", 5, [1, 1, 5]),
                                    ("122", 7, [2, 1, 19]),
                                    ("11222", 35, [9, 5, 131])]:
        word = tuple(map(int, letters))
        d, n, g, c, states = source(word)
        require(seed in {strip23(abs(x-y)) for x, y in combinations(states, 2)},
                "unpaid seed")
        run = orbit(seed, c)
        require(run["kind"] == "return" and run["rank"] == expected,
                "retained return-rank mismatch")
        result[letters] = {"D": d, "N": n, "G": g, "c": c,
                           "source_states": states, "seed": seed, "orbit": run}

    word = (1,) * 7 + (2,) * 10
    d, n, g, c, states = source(word)
    rank = [sum(word)-len(word), sum(e > 1 for e in word), min(states)]
    require(min(states) >= 33*c, "guard does not hold")
    require(5*sum(word) < 8*len(word), "source mean guard")
    result["guarded_test"] = {
        "word": list(word), "D": d, "N": n, "G": g, "c": c,
        "source_states": states, "source_rank": rank,
        "minimum_over_c": str(Fraction(min(states), c)),
    }
    bad = orbit(1890197, c)
    require([d, n, g, c] == [5077565, 248241347, 71, 71515],
            "guarded source parameters")
    require(strip23(abs(states[3]-states[14])) == 1890197,
            "guarded failing pair")
    require(bad["kind"] == "return" and bad["transient"] == 45
            and bad["rank"] == [40, 28, 1277093]
            and min(bad["states"]) == 153253 > c,
            "guarded higher-return witness")
    require(gcd(1890197, c) == 1, "failing seed conductor")
    require(bad["word"][:45] == list(map(int,
            "111314311322111411111111211121121511111111113")),
            "failing transient word")
    require(bad["loop"] == list(map(int,
            "22132212121212212421121111111111112112234111211412214213311111111121")),
            "failing primitive loop word")
    bad_d = (1 << sum(bad["loop"])) - 3**len(bad["loop"])
    require(bad_d // gcd(numerator(bad["loop"]), bad_d) == c,
            "failing target conductor")
    result["guarded_test"]["higher_return"] = {
        "seed": 1890197, "pair": [3, 14], "orbit": bad,
    }
    repair = orbit(3273787, c)
    require(strip23(abs(states[2]-states[12])) == 3273787,
            "guarded repair pair")
    require(repair["kind"] == "return" and repair["transient"] == 5
            and repair["word"][:5] == [2, 2, 1, 2, 1]
            and repair["rank"] == [10, 6, 3263141],
            "same-source strict repair")
    t = repair["loop"]
    require(t == list(map(int, "11111111422112313")), "literal repair loop")
    nt = numerator(t)
    require(len(t) == 17 and sum(t) == 27 and gcd(nt, d) == g
            and nt == 231683011, "full-gcd same-cell target")
    require(256*nt == 243*232438877 + 557*d,
            "repair intermediate full-divisor transport")
    for seed, pair, run in [(1890197, (3, 14), bad),
                            (3273787, (2, 12), repair)]:
        delta = g*abs(states[pair[0]]-states[pair[1]])
        q = delta//(g*seed)
        for h in range(len(run["word"])+1):
            prefix = run["word"][:h]
            require(q*g*(1 << sum(prefix))*run["states"][h]
                    == 3**h*delta + q*d*numerator(prefix),
                    "intermediate complete-divisor transport")
    result["guarded_test"]["same_source_repair"] = {
        "seed": 3273787, "pair": [2, 12], "target_N": nt,
        "target_G": gcd(nt, d), "orbit": repair,
    }
    controls = []
    for a, c, starts in [(3, -1, [5, 17]), (5, 1, [13, 17]),
                         (3, 1, [-1, -5, -17, 1])]:
        for x in starts:
            run = orbit(x, c, a)
            require(run["kind"] == "return" and run["transient"] == 0,
                    "native control cycle lost")
            controls.append({"multiplier": a, "forcing": c, "start": x,
                             "orbit": run})
    require(numerator((2, 2)) == (1 << 4)-3**2, "22 boundary")
    result["controls"] = controls
    return result
