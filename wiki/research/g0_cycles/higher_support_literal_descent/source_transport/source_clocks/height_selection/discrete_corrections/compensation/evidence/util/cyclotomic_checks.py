"""Exact tests of the cyclotomic admission argument, with scoped repairs."""

from checks import require
from output_paths import OUTPUT_DIR as OUT
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, lcm
from pathlib import Path
import json
import sys
from word_core import comps, carry, canon, prim, heights, info


def hom_cyclo(n, X, Y):
    val = X**n - Y**n
    for d in range(1, n):
        if n % d == 0:
            val //= hom_cyclo(d, X, Y)
    return val


def report(name, data):
    print(json.dumps({"name": name, "data": data}), flush=True)
    results[name] = data


def arc_examples(K, A, m, p):
    """All rooted common-height levels with exactly three arcs.

    Distinct actual words, not sampled random field triples. Count joint
    residue pairs and source-conditioned reversed targets. Canonicalize
    source words but keep the marked height levels as separate events.
    """
    stats = Counter()
    joint = Counter()
    first = None
    g = gcd(K, A)
    X, Y = (2 ** (A // g), m ** (K // g))
    for w in comps(K, A):
        if canon(w) != w or prim(w) != w:
            continue
        byH = {}
        for i, S, H in heights(w)[0]:
            byH.setdefault(H, []).append(i)
        for H, idx in byH.items():
            if len(idx) != 3:
                continue
            arcs = []
            for j, a in enumerate(idx):
                b = idx[(j + 1) % 3]
                arcs.append(w[a:b] if b > a else w[a:] + w[:b])
            rw = sum(arcs, ())
            tw = arcs[0] + arcs[2] + arcs[1]
            if canon(tw) == w:
                continue
            ca = [carry(v, m) for v in arcs]
            joint[ca[1] % p, ca[2] % p] += 1
            sr, tr = (carry(rw, m) % p, carry(tw, m) % p)
            stats["distinct_level_events"] += 1
            if sr == 0:
                stats["source_zero_events"] += 1
                stats["both_zero_events"] += tr == 0
                if tr == 0 and first is None:
                    first = {
                        "source": rw,
                        "target": tw,
                        "arcs": arcs,
                        "arc_carries": ca,
                        "source_C": carry(rw, m),
                        "target_C": carry(tw, m),
                        "source_rank": [info(rw, m)[2][0], str(info(rw, m)[2][1])],
                        "target_rank": [info(tw, m)[2][0], str(info(tw, m)[2][1])],
                        "source_q": info(rw, m)[0],
                        "target_q": info(tw, m)[0],
                    }
    return {
        "K": K,
        "A": A,
        "m": m,
        "p": p,
        "g": g,
        "X": X,
        "Y": Y,
        "counts": dict(stats),
        "joint": [[a, b, n] for (a, b), n in sorted(joint.items())],
        "first": first,
    }


def decode(w, m=3, b=1):
    D = 2 ** sum(w) - m ** len(w)
    vals = [Fraction(b * carry(w[i:] + w[:i], m), D) for i in range(len(w))]
    for i, e in enumerate(w):
        require(
            2**e * vals[(i + 1) % len(w)] == m * vals[i] + b,
            "2 ** e * vals[(i + 1) % len(w)] == m * vals[i] + b",
        )
        require(
            vals[i].numerator % 2 and vals[i].denominator % 2,
            "vals[i].numerator % 2 and vals[i].denominator % 2",
        )
    return vals


def local_swaps(K, A, m, prime_part):
    """Collect same-conductor strict descents with P_g already admitted.

    Operation is a simultaneous pair of disjoint adjacent letter exchanges.
    It changes heights and carries. Every admitted output is decoded exactly.
    """
    D = 2**A - m**K
    candidates = []
    zero_cases = []
    source_count = tested = single = double = attempts = 0
    lower_count = 0
    for w in comps(K, A):
        if canon(w) != w or prim(w) != w:
            continue
        cw = carry(w, m)
        if cw % prime_part:
            continue
        source_count += 1
        q, _, rank = info(w, m)
        seen = set()
        for anchor in range(K):
            rw = w[anchor:] + w[:anchor]
            cr = carry(rw, m)
            deltas = []
            for i in range(K - 1):
                if rw[i] == rw[i + 1]:
                    continue
                t = list(rw)
                t[i], t[i + 1] = (t[i + 1], t[i])
                dt = carry(tuple(t), m) - cr
                deltas.append((i, dt))
                single += dt % prime_part == 0
            for (i, di), (j, dj) in combinations(deltas, 2):
                if j <= i + 1:
                    continue
                attempts += 1
                t = list(rw)
                t[i], t[i + 1] = (t[i + 1], t[i])
                t[j], t[j + 1] = (t[j + 1], t[j])
                t = tuple(t)
                require(carry(t, m) - cr == di + dj, "carry(t, m) - cr == di + dj")
                ct = canon(t)
                if ct == w or ct in seen:
                    continue
                seen.add(ct)
                tested += 1
                if (di + dj) % prime_part:
                    continue
                double += 1
                qt, _, trank = info(t, m)
                zero_cases.append(
                    {
                        "source": rw,
                        "target": t,
                        "q": q,
                        "qt": qt,
                        "full_native": q % qt == 0,
                        "rotation": False,
                        "lower_rank": trank < rank,
                        "anchor": anchor,
                        "swap_indices": [i, j],
                        "delta": [di, dj],
                    }
                )
                if q % qt or trank >= rank:
                    continue
                lower_count += 1
                xs = decode(rw, m)
                ys = decode(t, m)
                if len(candidates) < 5:
                    candidates.append(
                        {
                            "source": rw,
                            "target": t,
                            "q": q,
                            "qt": qt,
                            "D": D,
                            "prime_part": prime_part,
                            "anchor": anchor,
                            "swap_indices": [i, j],
                            "delta": [di, dj],
                            "source_C": cr,
                            "target_C": carry(t, m),
                            "source_rank": [rank[0], str(rank[1])],
                            "target_rank": [trank[0], str(trank[1])],
                            "source_phases": [str(x) for x in xs],
                            "target_phases": [str(y) for y in ys],
                        }
                    )
    return {
        "K": K,
        "A": A,
        "m": m,
        "P": prime_part,
        "source_classes": source_count,
        "single_zero": single,
        "pair_attempts": attempts,
        "pairs_tested": tested,
        "pair_zero": double,
        "lower_classes": lower_count,
        "zero_cases": zero_cases,
        "examples": candidates,
    }


results = {}
u = (1, 1, 3)
w = u * 5
D = 2**25 - 3**15
F1 = 5
F5 = hom_cyclo(5, 32, 27)
C = carry(w, 3)
require(C % F1 == C % F5 == 0 and C % D != 0, "C % F1 == C % F5 == 0 and C % D != 0")
require(decode(w)[0] == Fraction(19, 5), "decode(w)[0] == Fraction(19, 5)")
report(
    "shared_prime_counterexample",
    {
        "u": u,
        "word": w,
        "D": D,
        "Phi1": F1,
        "Phi5": F5,
        "C": C,
        "remainder_D": C % D,
        "root": str(Fraction(C, D)),
    },
)
for args in [(10, 20, 3, 181), (8, 20, 5, 17), (12, 21, 3, 7)]:
    report("arc_joint_" + "_".join(map(str, args)), arc_examples(*args))
for args in [(10, 20, 3, 181), (12, 20, 3, 1753), (14, 24, 3, 6283)]:
    report("paired_swaps_" + "_".join(map(str, args)), local_swaps(*args))
(OUT / "cyclotomic_checks.json").write_text(json.dumps(results, indent=2) + "\n")
