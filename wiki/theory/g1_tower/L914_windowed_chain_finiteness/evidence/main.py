#!/usr/bin/env python3
"""Exact finite checks of L914's windowed chain equation; no infinite-orbit census.

Run from the repository root with uv run --no-sync python <this path>.
The default run takes about a second; --quick uses seeds below 600 in leg 1
and keeps legs 2-4 unchanged. Arithmetic is exact integer arithmetic.

  1. Window equation. On the orbits of all seeds below 3000, through their
     first 1, every anchor pair r < r' with at most four even steps between
     the exit e = r + d and r' is recomputed from the parity word alone: the
     identity 2^P m' = 3^R m + sum_u 2^u 3^o(u), gcd 1, a single positive
     coordinate equal to the sum of the others' absolute values, prime-to-6
     content q6(m) q6(m'), and recovery of the window word from the unit
     terms. Seeds below 200 also get an exhaustive vanishing-subsum check.
  2. Exhaustive boxes for clause (b)'s condition at eta = 1/3,
     m^3 m' <= 2^(2P): one-even-step windows with d, d' <= 200 and
     two-even-step windows 0 1^o 0 with d, d', o <= 60. The condition forces
     m < 2^P, so the least residue is the only candidate and each box is
     searched completely. The solution lists are pinned and every solution is
     replayed on the shortcut orbit of 2^d m - 1. The eta = 1/9 counts in the
     same boxes are reported, not asserted.
  3. Clause (d). The certificate 2^4 < 3^3 gives 2^80 <= 3^60; for each
     d_(k-2) <= 400 the largest depths the two inequalities allow satisfy
     2^(9P) 3^(9 d_(k-1)) <= 3^(81 d_(k-2)); every gap-one triple on the orbits
     of seeds below 3000 obeying the hypotheses of (d) satisfies
     m^9 m_k <= 2^(8P).
     Mutations: dropping a depth inequality (seed 2217 at time 0, depths
     1, 7, 3, banks 1109 and 1777), or asking for eta = 1/2, breaks the
     implication on finite triples.
  4. Clause (e). All canonical triples on seeds below 600, with a pd
     first source, canonical final passage and at most four total even
     steps, satisfy the explicit eta_E margin. Non-pd middle anchors,
     nonconsecutive triples and mixed windows are pinned separately.

These checks test the finite identity and the corollary algebra. They do not
verify Evertse's theorem, find its exceptional set, or prove a demand law.
No output file is written and no cached result is read.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd
import sys

from tools.core.harness import Checker, evidence_parser


def v2(n):
    if n == 0:
        raise ValueError("zero valuation argument")
    return (n & -n).bit_length() - 1


def v3(n):
    n, result = abs(n), 0
    while n % 3 == 0:
        n //= 3
        result += 1
    return result


def q6(n):
    n = abs(n)
    return n // (2 ** v2(n) * 3 ** v3(n))


def shortcut(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed):
    values = [seed]
    while values[-1] != 1:
        values.append(shortcut(values[-1]))
    return values


def anchor_times(values):
    return [t for t, x in enumerate(values) if x & 1 and (t == 0 or not values[t - 1] & 1)]


def window(values, r, r2):
    """Window data of the anchor pair r < r2, computed from parities alone."""
    d = v2(values[r] + 1)
    m = (values[r] + 1) >> d
    e = r + d
    word = [values[t] & 1 for t in range(e, r2)]
    d2 = v2(values[r2] + 1)
    m2 = (values[r2] + 1) >> d2
    terms = [(1 << u) * 3 ** sum(word[u + 1:]) for u, bit in enumerate(word) if bit == 0]
    return {"d": d, "m": m, "word": word, "d2": d2, "m2": m2, "terms": terms,
            "P": len(word) + d2, "R": d + sum(word), "E": len(terms)}


def recover_word(terms):
    pairs = sorted((v2(t), v3(t)) for t in terms)
    tau = pairs[-1][0] + 1
    evens = {u for u, _ in pairs}
    word = [0 if u in evens else 1 for u in range(tau)]
    ok = all(o == sum(word[u + 1:]) and t == (1 << u) * 3 ** o
             for (u, o), t in zip(pairs, sorted(terms, key=v2)))
    return word if ok else None


# Leg 1 -------------------------------------------------------------------

def leg_identity(checker, seed_max, subset_max):
    pairs = 0
    by_e = [0] * 5
    first_bad = None
    subset_checked = 0
    subset_ok = True
    for seed in range(1, seed_max):
        values = orbit_to_one(seed)
        times = anchor_times(values)
        for i, r in enumerate(times):
            e = r + v2(values[r] + 1)
            for r2 in times[i + 1:]:
                if r2 <= e:
                    continue
                data = window(values, r, r2)
                if data["E"] > 4:
                    break
                pairs += 1
                by_e[data["E"]] += 1
                x0 = (1 << data["P"]) * data["m2"]
                x1 = -(3 ** data["R"]) * data["m"]
                coords = [x0, x1] + [-t for t in data["terms"]]
                g = 0
                for c in coords:
                    g = gcd(g, c)
                ok = (sum(coords) == 0 and g == 1
                      and sum(1 for c in coords if c > 0) == 1
                      and max(abs(c) for c in coords) == x0
                      and x0 == sum(abs(c) for c in coords[1:])
                      and q6(x0) * q6(x1) * eval_prod(q6(t) for t in data["terms"])
                      == q6(data["m"]) * q6(data["m2"])
                      and q6(data["m"]) * q6(data["m2"]) <= data["m"] * data["m2"]
                      and recover_word(data["terms"]) == data["word"]
                      and data["word"][0] == 0 and data["word"][-1] == 0)
                if not ok and first_bad is None:
                    first_bad = (seed, r, r2)
                if seed < subset_max:
                    subset_checked += 1
                    idx = range(len(coords))
                    for size in range(1, len(coords)):
                        for chosen in combinations(idx, size):
                            if sum(coords[j] for j in chosen) == 0:
                                subset_ok = False
    print(f"  window pairs by even-step count E=1..4: {by_e[1:]}; subset-checked {subset_checked}")
    checker.check("window: identity, gcd 1, one positive coordinate, content and word recovery",
                  first_bad is None and pairs > 0, str(first_bad))
    checker.check("window: every E = 1, 2, 3, 4 occurs", all(by_e[1:]), str(by_e))
    checker.check("window: no proper vanishing subsum on the exhaustively checked pairs",
                  subset_ok and subset_checked > 0, str(subset_checked))


def eval_prod(values):
    result = 1
    for value in values:
        result *= value
    return result


# Leg 2 -------------------------------------------------------------------

PIN_E1 = [(1, 1), (1, 3), (2, 5), (3, 1), (5, 5)]
PIN_E2 = [(1, 1, 1), (1, 3, 1), (2, 3, 4), (2, 5, 1), (3, 0, 4), (3, 1, 13), (3, 2, 6),
          (3, 6, 6), (4, 1, 2), (4, 2, 6), (5, 1, 2), (5, 2, 29), (6, 1, 6)]


def holds(m, m2, p, num, den):
    """m * m2^(num/den) <= 2^((den-num)/den * p), exactly."""
    return m ** den * m2 ** num <= 1 << ((den - num) * p)


def replay(d, m, word, d2, m2):
    x = (m << d) - 1
    if v2(x + 1) != d:
        return False
    for _ in range(d):
        if not x & 1:
            return False
        x = shortcut(x)
    for bit in word:
        if (x & 1) != bit:
            return False
        x = shortcut(x)
    return x & 1 == 1 and v2(x + 1) == d2 and (x + 1) >> d2 == m2


def box_e1(dmax, num, den):
    found = []
    for d in range(1, dmax + 1):
        for d2 in range(1, dmax + 1):
            p = d2 + 1
            m = -pow(3, -d, 1 << p) % (1 << p)
            total = 3 ** d * m + 1
            if v2(total) != p:
                continue
            m2 = total >> p
            if holds(m, m2, p, num, den):
                found.append((d, d2, m, m2))
    return found


def box_e2(dmax, num, den):
    found = []
    for d in range(1, dmax + 1):
        for o in range(0, dmax + 1):
            kappa = 3 ** o + (1 << (o + 1))
            for d2 in range(1, dmax + 1):
                p = o + 2 + d2
                m = -kappa * pow(3, -(d + o), 1 << p) % (1 << p)
                total = 3 ** (d + o) * m + kappa
                if m % 2 == 0 or v2(total) != p:
                    continue
                m2 = total >> p
                if holds(m, m2, p, num, den):
                    found.append((d, o, d2, m, m2))
    return found


def leg_boxes(checker):
    e1 = box_e1(200, 1, 3)
    e2 = box_e2(60, 1, 3)
    checker.check("box E=1, eta=1/3: solutions are exactly the pinned depth pairs",
                  [(d, d2) for d, d2, _, _ in e1] == PIN_E1, str([(d, d2) for d, d2, _, _ in e1]))
    checker.check("box E=2, eta=1/3: solutions are exactly the pinned depth triples",
                  [(d, o, d2) for d, o, d2, _, _ in e2] == PIN_E2,
                  str([(d, o, d2) for d, o, d2, _, _ in e2]))
    replayed = (all(replay(d, m, [0], d2, m2) for d, d2, m, m2 in e1)
                and all(replay(d, m, [0] + [1] * o + [0], d2, m2) for d, o, d2, m, m2 in e2))
    checker.check("box: every solution is an actual anchor pair of the orbit of 2^d m - 1",
                  replayed)
    forced = (all(m < 1 << (d2 + 1) for _, d2, m, _ in e1)
              and all(m < 1 << (o + 2 + d2) for _, o, d2, m, _ in e2))
    checker.check("box: every solution has source bank below 2^P, so the search is complete",
                  forced)
    # Monotonicity in eta: the eta = 1/3 solutions are among the eta = 1/9 solutions.
    e1_9 = box_e1(200, 1, 9)
    e2_9 = box_e2(40, 1, 9)
    print(f"  eta=1/9 counts (reported): E=1 box 200 -> {len(e1_9)}, E=2 box 40 -> {len(e2_9)}")
    checker.check("box: the eta = 1/3 solutions persist at eta = 1/9",
                  set(e1) <= set(e1_9) and {t for t in e2 if max(t[:3]) <= 40} <= set(e2_9))


# Leg 3 -------------------------------------------------------------------

def depth_ok(d0, d1, d2):
    return 3 * d1 <= 5 * d0 + 2 and 3 * d2 <= 5 * d1 + 2


def leg_corollary(checker, seed_max):
    checker.check("(d): certificate 2^4 < 3^3, hence 2^80 <= 3^60",
                  2 ** 4 < 3 ** 3 and 2 ** 80 <= 3 ** 60)
    # The margin side 2^(9P) 3^(9 d_(k-1)) grows with d_(k-1) and d_k, so the largest
    # depths the two inequalities allow are the extreme case for each d_(k-2).
    algebra_ok = True
    for d0 in range(1, 401):
        d1 = (5 * d0 + 2) // 3
        d2 = (5 * d1 + 2) // 3
        p = d1 + d2 + 2
        if not (9 * p <= 80 * d0 and 9 * d1 <= 21 * d0
                and 2 ** (9 * p) * 3 ** (9 * d1) <= 3 ** (81 * d0)):
            algebra_ok = False
    checker.check("(d): the extreme depth triple for each d_(k-2) <= 400 obeys the margin inequality",
                  algebra_ok)
    tested, pd_tested, violated = 0, 0, None
    no_ratio_break, strong_break = None, None
    for seed in range(1, seed_max):
        values = orbit_to_one(seed)
        times = anchor_times(values)
        score = [3 * v2(x + 1) - 2 * t for t, x in enumerate(values)]
        for i in range(len(times) - 2):
            r0, r1, r2 = times[i], times[i + 1], times[i + 2]
            d0, d1, d2 = (v2(values[r] + 1) for r in (r0, r1, r2))
            if r1 != r0 + d0 + 1 or r2 != r1 + d1 + 1:
                continue
            m0, m2 = (values[r0] + 1) >> d0, (values[r2] + 1) >> d2
            p = d1 + d2 + 2
            if m2 > 3 ** d1:
                continue
            if not depth_ok(d0, d1, d2):
                if no_ratio_break is None and not holds(m0, m2, p, 1, 9):
                    no_ratio_break = (seed, r0, d0, d1, d2)
                continue
            tested += 1
            if all(score[r] >= max(score[r + 1:]) for r in (r0, r1)):
                pd_tested += 1
            if not holds(m0, m2, p, 1, 9) and violated is None:
                violated = (seed, r0)
            if strong_break is None and not holds(m0, m2, p, 1, 2):
                strong_break = (seed, r0, d0, d1, d2)
    print(f"  (d) triples on orbits: {tested} with the depth inequalities, {pd_tested} with pd sources")
    checker.check("(d): every hypothesis triple satisfies m^9 m_k <= 2^(8P)",
                  violated is None and tested > 0 and pd_tested > 0, str(violated))
    checker.check("(d) mutation: without the depth inequalities the condition fails somewhere",
                  no_ratio_break == (2217, 0, 1, 7, 3), str(no_ratio_break))
    checker.check("(d) mutation: the margin eta = 1/2 fails on some hypothesis triple",
                  strong_break is not None, str(strong_break))


def leg_general_windows(checker):
    """The first-1 suffix certifies pd; every later cycle score is smaller."""
    count, bad = 0, None
    examples = {}
    for seed in range(1, 600):
        values = orbit_to_one(seed)
        times = anchor_times(values)
        scores = [3 * v2(x + 1) - 2 * t for t, x in enumerate(values)]
        suffix = scores[:]
        for t in range(len(values) - 2, -1, -1):
            suffix[t] = max(suffix[t], suffix[t + 1])
        for a, r0 in enumerate(times):
            if scores[r0] != suffix[r0]:
                continue
            for c in range(a + 2, len(times)):
                r2 = times[c]
                merged = window(values, r0, r2)
                e = merged["E"]
                if e > 4:
                    break
                for b in range(a + 1, c):
                    r1 = times[b]
                    final = window(values, r1, r2)
                    m2 = merged["m2"]
                    if m2 > 3 ** final["R"]:
                        continue
                    first = window(values, r0, r1)
                    den = 5 * (e + 1) * 2 ** e
                    d, m, p, length = merged["d"], merged["m"], merged["P"], r2 - r0
                    ok = (3 * d + 2 * length <= 3 * (e + 1) * 2 ** e * d
                          and 3 * p <= 5 * length
                          and final["R"] <= length
                          and 2 ** p * 3 ** final["R"] <= 3 ** (den * first["R"])
                          and holds(m, m2, p, 1, den))
                    if not ok and bad is None:
                        bad = (seed, r0, r1, r2, e)
                    count += 1
                    item = (seed, r0, r1, r2, e)
                    if scores[r1] != suffix[r1]:
                        examples.setdefault("non_pd_middle", item)
                    if b > a + 1 or c > b + 1:
                        examples.setdefault("nonconsecutive", item)
                    if first["E"] != 1 or final["E"] != 1:
                        examples.setdefault("mixed_windows", item)
                    if not holds(m, m2, p, 1, 2):
                        examples.setdefault("eta_half", item)
    checker.check("(e): all 3317 hypothesis triples satisfy the explicit margin",
                  bad is None and count == 3317, str((count, bad)))
    checker.check("(e): non-pd middle anchor is covered",
                  examples.get("non_pd_middle") == (27, 23, 30, 33, 4), str(examples))
    checker.check("(e): nonconsecutive anchor triple is covered",
                  examples.get("nonconsecutive") == (25, 0, 2, 9, 4), str(examples))
    checker.check("(e): mixed even windows are covered",
                  examples.get("mixed_windows") == (7, 0, 4, 7, 3), str(examples))
    checker.check("(e) mutation: eta=1/2 fails at the pinned hypothesis triple",
                  examples.get("eta_half") == (17, 0, 2, 5, 3), str(examples))


def main():
    parser = evidence_parser(__doc__.splitlines()[0])
    args = parser.parse_args()
    seed_max = 600 if args.quick else 3000
    checker = Checker()
    print(f"leg 1: window equation, seeds below {seed_max}")
    leg_identity(checker, seed_max, 200)
    print("leg 2: exhaustive boxes for the margin condition")
    leg_boxes(checker)
    print("leg 3: clause (d), seeds below 3000")
    leg_corollary(checker, 3000)
    print("leg 4: clause (e), seeds below 600")
    leg_general_windows(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
