#!/usr/bin/env python3
"""Reviewer's independent check of (P1), (P2), (P4), (P5) on actual orbits.

Route. The future maximum M_t = max_{s >= t} B_s, with B_s = 3 v2(y_s) - 2s
and y_s = x_s + 1, is computed by a FORWARD scan from t with a certified
stopping rule, not by a backward suffix maximum down to the cycle {1, 2}.
For s' >= s the step fact log2 y_(s') <= log2 y_s + b (s' - s) with
2 - 3b > 0 gives B_(s') <= 3 log2 y_s - 2s < 3 bitlen(y_s) - 2s =: ub(s).
So once ub(s) <= R, the running maximum R of B over [t, s) is M_t, and no
later time attains it. The orbit is extended lazily; nothing assumes that
it reaches 1.

Orbits: odd starts 3..ODD_TOP; starts 2^m - 1 (depth m at time 0) for
m = 2..MERSENNE_TOP; random odd starts; and starts built from a prescribed
parity vector (deep odd runs separated by gaps that contain other odd runs,
each gap shorter than 3/2 of the next deep run), realized exactly by the
residue-class construction T^t(x + 2^t) = T^t(x) + 3^(o_t).

Checked, at every time t before the orbit first reaches 1:
  P1  the scan terminates, and the last maximiser of B on [t, oo) is pd;
  P2  a pd time c + i (0 <= i < a_c) in the run of an anchor c makes c pd;
  P4  for every pd anchor c whose exit e = c + a_c is not pd, the least
      s* >= e with B_(s*) = M_e is > e, odd, an anchor, pd, equals the next
      pd anchor found by direct search, and 2 (s* - e) < 3 a_(s*);
  P5  2^(a_c + G) y_(s*) <= 3^(a_c + G) y_c and y_(s*) < y_c^16.
It also counts the pd exits that have other (non-pd) anchors strictly
between e and s*, so that the case "other runs between" is seen to occur,
and records how near the exit rule comes to equality (largest 2G / 3d',
times 1000, floored) and how often G >= d', so that the leg is seen to be
able to fail under a sharper constant.
"""

import random
import sys

ODD_TOP = 4001
MERSENNE_TOP = 80
RANDOM_COUNT = 100
RANDOM_BITS = (48, 200)
PARITY_COUNT = 12
SEED = 20261129


def step(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


class Orbit:
    """An orbit with lazily extended arrays and memoised forward scans."""

    def __init__(self, x0: int) -> None:
        self.xs = [x0]
        self.a = [v2(x0 + 1)]
        self.score = [3 * self.a[0]]
        self.ub = [3 * (x0 + 1).bit_length()]
        self.memo: dict[int, tuple[int, int, int]] = {}

    def extend_to(self, length: int) -> None:
        while len(self.xs) < length:
            s = len(self.xs)
            x = step(self.xs[-1])
            self.xs.append(x)
            d = v2(x + 1)
            self.a.append(d)
            self.score.append(3 * d - 2 * s)
            self.ub.append(3 * (x + 1).bit_length() - 2 * s)

    def scan(self, t: int) -> tuple[int, int, int]:
        """Return (M_t, first maximiser, last maximiser) by forward scan."""
        if t in self.memo:
            return self.memo[t]
        best = None
        first = last = t
        s = t
        while True:
            if s >= len(self.xs):
                self.extend_to(2 * len(self.xs) + 64)
            if best is not None and self.ub[s] <= best:
                break
            value = self.score[s]
            if best is None or value > best:
                best, first, last = value, s, s
            elif value == best:
                last = s
            s += 1
        self.memo[t] = (best, first, last)
        return self.memo[t]

    def pd(self, t: int) -> bool:
        return self.scan(t)[1] == t

    def is_anchor(self, t: int) -> bool:
        self.extend_to(t + 1)
        return bool(self.xs[t] & 1) and (t == 0 or self.xs[t - 1] % 2 == 0)


def realize(parities: list[int]) -> int:
    """Return the x in [0, 2^L) whose first L parities are the given ones."""
    x = v = odd = 0
    for t, bit in enumerate(parities):
        if (v & 1) != bit:
            x += 1 << t
            v += 3 ** odd
        if v & 1:
            odd += 1
        v = step(v)
    return x


def parity_vector(rng: random.Random) -> list[int]:
    """Deep odd runs d_i with gaps G_i, 1 <= G_i, 2 G_i < 3 d_(i+1)."""
    depths = [rng.randint(8, 16)]
    while sum(depths) < 250:
        depths.append(int(depths[-1] * rng.uniform(1.0, 1.6)) + rng.randint(0, 3))
    bits: list[int] = []
    for d, d_next in zip(depths, depths[1:]):
        bits += [1] * d
        gap = rng.randint(1, max(1, (3 * d_next - 1) // 2))
        middle = [int(rng.random() < 0.55) for _ in range(max(0, gap - 2))]
        bits += [0] + middle + ([0] if gap >= 2 else [])
    bits += [1] * depths[-1] + [0]
    return bits


def check_orbit(x0: int, tally: dict[str, int]) -> None:
    orbit = Orbit(x0)
    end = 0
    while True:
        orbit.extend_to(end + 1)
        if orbit.xs[end] == 1:
            break
        end += 1
    end += 1
    for t in range(end):
        _, _, last = orbit.scan(t)
        tally["P1 times"] += 1
        tally["P1 fail"] += not orbit.pd(last)
    anchors = [c for c in range(end) if orbit.is_anchor(c)]
    pd_anchor_list = []
    for c in anchors:
        tally["anchors"] += 1
        inside = any(orbit.pd(c + i) for i in range(orbit.a[c]))
        tally["P2 fail"] += inside and not orbit.pd(c)
        if orbit.pd(c):
            pd_anchor_list.append(c)
    for c in pd_anchor_list:
        e = c + orbit.a[c]
        if orbit.pd(e):
            tally["pd exits (skipped)"] += 1
            continue
        tally["P4 cases"] += 1
        m_e, star, _ = orbit.scan(e)
        orbit.extend_to(star + 2)
        ok = star > e and orbit.xs[star] & 1 and orbit.is_anchor(star) and orbit.pd(star)
        # next pd anchor after c by direct search, independent of s*
        nxt = c + 1
        while not (orbit.is_anchor(nxt) and orbit.pd(nxt)):
            nxt += 1
        ok = ok and nxt == star
        between = sum(1 for r in range(e + 1, star) if orbit.is_anchor(r))
        if between:
            tally["P4 cases with other runs between"] += 1
            tally["most other runs between"] = max(tally["most other runs between"], between)
        gap = star - e
        ok = ok and 2 * gap < 3 * orbit.a[star]
        tally["P4 fail"] += not ok
        # sharpness of the exit rule: cases with G >= d' (so 2G < 2d' would fail)
        tally["P4 cases with G >= d' (a rule 2G < 2d' would fail)"] += gap >= orbit.a[star]
        worst = tally["largest 2G / 3d' seen (x1000)"]
        tally["largest 2G / 3d' seen (x1000)"] = max(worst, 2000 * gap // (3 * orbit.a[star]))
        y, y2 = orbit.xs[c] + 1, orbit.xs[star] + 1
        span = orbit.a[c] + gap
        tally["P5 fail"] += not ((y2 << span) <= 3 ** span * y and y2 < y ** 16)
        tally["largest bitlen ratio h'/h seen (x1000)"] = max(
            tally["largest bitlen ratio h'/h seen (x1000)"],
            1000 * y2.bit_length() // y.bit_length())


def main() -> int:
    rng = random.Random(SEED)
    tally: dict[str, int] = {key: 0 for key in (
        "orbits", "P1 times", "P1 fail", "anchors", "P2 fail", "P4 cases", "P4 fail",
        "P5 fail", "pd exits (skipped)", "P4 cases with other runs between",
        "most other runs between", "P4 cases with G >= d' (a rule 2G < 2d' would fail)",
        "largest 2G / 3d' seen (x1000)", "largest bitlen ratio h'/h seen (x1000)")}
    starts = list(range(3, ODD_TOP + 1, 2))
    starts += [(1 << m) - 1 for m in range(2, MERSENNE_TOP + 1)]
    starts += [rng.getrandbits(rng.randint(*RANDOM_BITS)) | 1 for _ in range(RANDOM_COUNT)]
    built = 0
    for _ in range(PARITY_COUNT):
        bits = parity_vector(rng)
        x0 = realize(bits)
        # confirm the realized orbit follows the prescribed parities
        x, good = x0, x0 > 0
        for bit in bits:
            good = good and (x & 1) == bit
            x = step(x)
        built += good
        starts.append(x0)
    for x0 in starts:
        tally["orbits"] += 1
        check_orbit(x0, tally)
    for key, value in tally.items():
        print(f"  {key}: {value}")
    print(f"  parity-vector starts realized exactly: {built}/{PARITY_COUNT}")
    failures = tally["P1 fail"] + tally["P2 fail"] + tally["P4 fail"] + tally["P5 fail"]
    exercised = tally["P4 cases with other runs between"] > 0 and built == PARITY_COUNT
    print("PASS" if failures == 0 and exercised else "FAIL")
    return 0 if failures == 0 and exercised else 1


if __name__ == "__main__":
    sys.exit(main())
