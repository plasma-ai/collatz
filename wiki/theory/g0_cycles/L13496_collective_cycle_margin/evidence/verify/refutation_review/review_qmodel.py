#!/usr/bin/env python3
"""Counterexample search for L13496 in the models T_q(x) = x/2 (x even),
(3x + q)/2 (x odd), q odd, 1 <= q <= 61, on the positive integers.

For each q, every cycle that has a point <= N = 20000 is found (each start
<= N is followed until it meets a value whose fate is known or repeats;
a path longer than 10^6 steps raises). P_q is the set of points of these
cycles, so F_q(V) = #(P_q in [1, V]) is exact for V <= N. All cycles are
counted, including {q, 2q} (the image of {1, 2}), which only makes the
counting test harder to pass.

Tests (exact integers and Fractions unless marked float):
- clause (a) analog: F_q(V)^20 <= 10^20 V^19 at every point V of P_q
  (exact), with the largest ratio F_q(V) / (10 V^(19/20)) (float);
- which proof steps fail in the model, with the first witness: Lemma 2.2's
  cap c <= 2^(j-o)(3^o - 2^o) and (2a) T^j(x) < 3^(o+1) on points of P_q;
  section 1.5 (no point divisible by 3); Lemma 7.1 (at most two points of
  P_q per class mod 2^j in [1, 3 * 2^j]); Lemma 4.1 (i) in its q = 1 form
  (product of 1 + 1/(3x) over odd points = 2^n / 3^K) and (iv) in its
  q = 1 form (eta < (sum of 1/x) / (4 ln 2), float);
- the q-form of Lemma 4.1 (i), product of 1 + q/(3x) = 2^n / 3^K (exact);
- clause (b) first-sentence analog over the cycles found, at Z = each
  cycle minimum: the largest ratio of the sum of eta_C over cycles with
  z_C >= Z to (50 / ln 2) Z^(-1/20) (float; a lower bound on the true sum,
  so a ratio above 1 would be a counterexample);
- clause (c) analog: for flat cycles, eta_C < B(K) (float).
"""

import math
import sys
from fractions import Fraction

N = 20000
LIMIT = 10**6
THETA = math.log2(3)


def step(x, q):
    return (3 * x + q) // 2 if x % 2 else x // 2


def cycles_of(q):
    done = set()
    cycles = []
    for start in range(1, N + 1):
        if start in done:
            continue
        path, index, x = [], {}, start
        while x not in done and x not in index:
            index[x] = len(path)
            path.append(x)
            x = step(x, q)
            if len(path) > LIMIT:
                raise ArithmeticError(f"q = {q}: start {start} exceeds {LIMIT} steps")
        if x in index:
            cycles.append(path[index[x]:])
        done.update(path)
    return cycles


def flat_bound(k):
    return 50 * 10 ** (1 / 19) / math.log(2) * (2 * math.log2(2 * k) / k) ** (1 / 380)


def main():
    witnesses = {}
    worst_a = (0.0, None)
    worst_b = (0.0, None)
    flat_bad = 0
    identity_q_bad = 0
    summary = []
    for q in range(1, 62, 2):
        cycles = cycles_of(q)
        points = sorted(x for c in cycles for x in c)
        if len(points) != len(set(points)):
            raise ArithmeticError("cycles overlap")
        # clause (a) analog, exact at every jump of F_q
        for count, v in enumerate(points, start=1):
            if not (count**20 <= 10**20 * v**19):
                witnesses.setdefault("clause (a) analog FAILS", (q, v, count))
            ratio = count / (10 * v ** 0.95)
            if ratio > worst_a[0]:
                worst_a = (ratio, (q, v, count))
        point_set = set(points)
        # section 1.5
        for x in points:
            if x % 3 == 0:
                witnesses.setdefault("1.5 (no multiple of 3) fails", (q, x))
                break
        # Lemma 7.1
        for j in range(1, 16):
            classes = {}
            for x in points:
                if x <= 3 * 2**j:
                    classes[x % 2**j] = classes.get(x % 2**j, 0) + 1
            hit = [r for r, c in classes.items() if c >= 3]
            if hit:
                witnesses.setdefault("7.1 (two points per class) fails", (q, j, hit[0]))
                break
        # Lemma 2.2 cap and (2a) on points of P_q
        for x in points[:200]:
            y, o = x, 0
            for j in range(1, 25):
                o += y % 2
                y = step(y, q)
                c = 2**j * y - 3**o * x
                if not (0 <= c <= 2 ** (j - o) * (3**o - 2**o)):
                    witnesses.setdefault("Lemma 2.2 cap fails", (q, x, j, o, c))
                if x < 2 ** (j + 1) and not (y < 3 ** (o + 1)):
                    witnesses.setdefault("(2a) fails", (q, x, j, o, y))
        # Lemma 4.1 and clause (c) per cycle
        etas = []
        for c in cycles:
            n, k = len(c), sum(x % 2 for x in c)
            odd = [x for x in c if x % 2]
            product_1 = Fraction(1)
            product_q = Fraction(1)
            for x in odd:
                product_1 *= 1 + Fraction(1, 3 * x)
                product_q *= 1 + Fraction(q, 3 * x)
            target = Fraction(2**n, 3**k)
            if product_1 != target:
                witnesses.setdefault("4.1 (i) q = 1 form fails", (q, min(c), n, k))
            identity_q_bad += product_q != target
            eta = n - k * THETA
            mass = sum(1 / x for x in c)
            if not (eta < mass / (4 * math.log(2))):
                witnesses.setdefault("4.1 (iv) q = 1 form fails (float)", (q, min(c), n, k, eta, mass))
            etas.append((min(c), eta))
            # flatness: runs of odd points in cyclic order
            starts = [c[i] for i in range(n) if c[i] % 2 and c[i - 1] % 2 == 0]
            m = len(starts)
            if m and max(starts) <= m * min(starts) and not (eta < flat_bound(k)):
                flat_bad += 1
        # clause (b) first sentence analog over found cycles
        etas.sort()
        suffix = 0.0
        for z, eta in reversed(etas):
            suffix += eta
            ratio = suffix / (50 / math.log(2) * z ** (-1 / 20))
            if ratio > worst_b[0]:
                worst_b = (ratio, (q, z, suffix))
        summary.append((q, len(cycles), len(points), min(points) if points else None))
    print("q, number of cycles with a point <= N, points, least point:")
    print("  " + "; ".join(f"q={q}: {nc} cycles, {np} points" for q, nc, np, _ in summary))
    print(f"clause (a) analog: largest F_q(V) / (10 V^(19/20)) = {worst_a[0]:.4f} at (q, V, F) = {worst_a[1]}")
    print(f"clause (b) first-sentence analog: largest ratio = {worst_b[0]:.4f} at (q, Z, sum) = {worst_b[1]}")
    print(f"clause (c) analog: flat cycles with eta >= B(K): {flat_bad}")
    print(f"q-form of Lemma 4.1 (i) failures: {identity_q_bad}")
    print("first witnesses of steps that fail in the models (key: q, ...):")
    for key in sorted(witnesses):
        print(f"  {key}: {witnesses[key]}")
    failed = "clause (a) analog FAILS" in witnesses or worst_b[0] > 1 or flat_bad or identity_q_bad
    print("COUNTEREXAMPLE FOUND" if failed else "no counterexample to the clause analogs in these models")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
