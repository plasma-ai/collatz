#!/usr/bin/env python3
"""Grader's own checks for the review of L13494, by routes of its own.

Part A. Section 2 on actual orbits, by the direct definition of a pd time.
A time t is pd when B_t >= B_s for every s >= t, with B_s = 3 v2(y_s) - 2s
and y_s = x_s + 1. Each orbit is followed to its first 1, at time tau, and
then CUT more steps around the cycle 1 -> 2 -> 1. In the cycle the scores
are B_(tau+2j) = 3 - 2(tau+2j) and B_(tau+2j+1) = -2(tau+2j+1), so every
score after tau + 2m is below B_(tau+2m). Hence for t <= tau + CUT - 2 the
condition "B_t >= B_s for s in [t, tau + CUT]" is the definition exactly.
Each pd status is decided by comparing B_t with every later computed
score one by one: no suffix maximum and no forward stopping rule.

For every anchor c <= tau: a pd time in its run makes c pd (P2). For every
pd anchor c <= tau whose exit e is not pd: the least s >= e with B_s equal
to the maximum of the later scores is the next pd anchor found by direct
search, 2 (c' - e) < 3 a_(c') (P4), and 2^(a_c + G) y_(c') <= 3^(a_c + G)
y_c and y_(c') < y_c^16 (P5), in exact integers. It counts the cases where
c is tau itself (the first arrival at 1) and the cases with other anchors
strictly between e and c'.

Part B. Numerical inequalities of sections 4, 5 and 7 with the decimal
module: exp and ln are correctly rounded at 80 significant digits, and a
comparison counts only if its margin exceeds 10^-40 of the larger side.
"""

import math
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

CUT = 24
ODD_TOP = 4001
MERSENNE_TOP = 80
RANDOM_COUNT = 60
RANDOM_BITS = (48, 160)
SEED = 2911
TOLERANCE = Decimal(10) ** -40
FAILS: list[str] = []


def check(label: str, ok: bool) -> None:
    """Print a labelled result and record a failure."""
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILS.append(label)


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(n: int) -> int:
    """Return the exponent of 2 in a positive integer."""
    count = 0
    while n % 2 == 0:
        n //= 2
        count += 1
    return count


def orbit_cases(x0: int, tally: dict[str, object]) -> None:
    """Check P2, P4 and P5 on the orbit of x0 by the direct definition."""
    xs = [x0]
    while xs[-1] != 1:
        xs.append(step(xs[-1]))
    tau = len(xs) - 1
    for _ in range(CUT):
        xs.append(step(xs[-1]))
    depth = [v2(x + 1) for x in xs]
    score = [3 * depth[t] - 2 * t for t in range(len(xs))]
    horizon = tau + CUT - 2
    pd = [all(score[t] >= score[s] for s in range(t, len(xs))) for t in range(horizon + 1)]
    anchor = [xs[t] % 2 == 1 and (t == 0 or xs[t - 1] % 2 == 0) for t in range(horizon + 1)]
    for c in range(tau + 1):
        if anchor[c]:
            tally["anchors"] += 1
            if any(pd[c + i] for i in range(depth[c])) and not pd[c]:
                tally["P2 fail"] += 1
    for c in range(tau + 1):
        if not (anchor[c] and pd[c]):
            continue
        e = c + depth[c]
        if pd[e]:
            tally["pd exits that are pd"] += 1
            continue
        tally["P4 cases"] += 1
        tally["P4 cases at the first arrival at 1"] += c == tau
        top = max(score[e:])
        star = next(s for s in range(e, len(xs)) if score[s] == top)
        nxt = next(t for t in range(c + 1, horizon + 1) if anchor[t] and pd[t])
        gap = nxt - e
        ok = star == nxt and 2 * gap < 3 * depth[nxt]
        tally["P4 fail"] += not ok
        if any(anchor[r] for r in range(e + 1, nxt)):
            tally["P4 cases with other anchors between"] += 1
        tally["largest 2G/(3d')"] = max(tally["largest 2G/(3d')"],
                                       Fraction(2 * gap, 3 * depth[nxt]))
        y, y2 = xs[c] + 1, xs[nxt] + 1
        span = depth[c] + gap
        tally["P5 fail"] += not (2 ** span * y2 <= 3 ** span * y and y2 < y ** 16)
        tally["largest h'/h"] = max(tally["largest h'/h"], math.log2(y2) / math.log2(y))


def part_a() -> None:
    """Run Part A on odd starts, starts 2^m - 1 and random odd starts."""
    rng = random.Random(SEED)
    starts = list(range(3, ODD_TOP + 1, 2))
    starts += [2 ** m - 1 for m in range(2, MERSENNE_TOP + 1)]
    starts += [rng.getrandbits(rng.randint(*RANDOM_BITS)) | 1 for _ in range(RANDOM_COUNT)]
    tally: dict[str, object] = {
        "anchors": 0, "P2 fail": 0, "P4 cases": 0, "P4 fail": 0, "P5 fail": 0,
        "pd exits that are pd": 0, "P4 cases at the first arrival at 1": 0,
        "P4 cases with other anchors between": 0,
        "largest 2G/(3d')": Fraction(0), "largest h'/h": 0.0}
    for x0 in starts:
        orbit_cases(x0, tally)
    print(f"  orbits: {len(starts)}")
    for key, value in tally.items():
        shown = f"{float(value):.4f}" if key.startswith("largest") else value
        print(f"  {key}: {shown}")
    check("A P2: a pd time in a run makes its anchor pd", tally["P2 fail"] == 0)
    check("A P4: first maximiser after a non-pd exit is the next pd anchor, 2G < 3d'",
          tally["P4 fail"] == 0 and tally["P4 cases"] > 0)
    check("A P5: height step exact and y' < y^16", tally["P5 fail"] == 0)
    check("A one P4 case per orbit is the first arrival at 1",
          tally["P4 cases at the first arrival at 1"] == len(starts))
    check("A other anchors lie between the exit and the next pd anchor in some cases",
          tally["P4 cases with other anchors between"] > 0)


def less(small: Decimal, large: Decimal) -> bool:
    """Return whether small < large with a margin above the tolerance."""
    return large - small > TOLERANCE * max(abs(small), abs(large), Decimal(1))


def part_b() -> None:
    """Run Part B with correctly rounded decimal exp and ln."""
    getcontext().prec = 80
    ln = lambda value: Decimal(value).ln()
    ln2, ln3 = ln(2), ln(3)
    b = ln3 / ln2 - 1
    check(f"B (1+b)/(1-3b/2) = {float((1 + b) / (1 - 3 * b / 2)):.6f} < 16",
          less((1 + b) / (1 - 3 * b / 2), Decimal(16)))
    check("B 5 - 3 log2 3 > 0", less(Decimal(0), 5 - 3 * ln3 / ln2))
    check(f"B 3 ln 2 = {float(3 * ln2):.6f} < 2.1", less(3 * ln2, Decimal("2.1")))
    check(f"B ln 200 = {float(ln(200)):.6f} < 5.3", less(ln(200), Decimal("5.3")))
    check(f"B ln 16 = {float(ln(16)):.6f} < 3", less(ln(16), Decimal(3)))
    worst, where, ok = None, None, True
    for n in range(2, 4001):
        inner = ln(4 * (n + 1))
        value = 3 * (n + 8) ** 2 * ln2 + (n + 4) * ln(200) + inner.ln() + inner.ln().ln()
        bound = Decimal(3 * (n + 8) ** 2)
        ok = ok and less(value, bound)
        if worst is None or bound - value < worst:
            worst, where = bound - value, n
    check(f"B ln C_2(n) < 3(n+8)^2 for n = 2..4000; smallest margin {float(worst):.4f}"
          f" at n = {where}", ok)
    k = 3
    rho = k * 16 ** (k + 2)
    check(f"B k = 3: ln rho = {float(ln(rho)):.6f} < 10k, and 5000 k^3 = 135000 >="
          f" 1000 (k+1) log2(2k+2) = 12000",
          less(ln(rho), Decimal(10 * k)) and 5000 * k ** 3 >= 1000 * (k + 1) * 3)
    for beta, name in ((1000 * k, "section 5"), (4 * (k + 30) ** 2, "section 7.2")):
        left = Decimal(2 * beta).exp() - 3 * k
        right = Decimal(beta).exp() * ln(rho)
        check(f"B k = 3, {name}: (e^({2 * beta}) - 9)/ln rho > e^({beta})", less(right, left))
    check("B k = 3, section 7.2: sqrt(8) * 33 <= 88 * 3 and"
          " ln 3 + 48 * 4 + 3 * 12^2 <= 4 * 33^2",
          less(Decimal(8).sqrt() * 33, Decimal(264))
          and less(ln(3) + 192 + 432, Decimal(4 * 33 ** 2)))


def main() -> int:
    """Run both parts and return the exit status."""
    print("Part A")
    part_a()
    print("Part B")
    part_b()
    print("ALL PASS" if not FAILS else f"{len(FAILS)} FAILED")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
