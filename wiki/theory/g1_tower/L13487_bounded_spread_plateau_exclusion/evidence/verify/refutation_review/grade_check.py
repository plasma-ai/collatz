#!/usr/bin/env python3
"""Grader's own check of the numbers on the L13487 card and of finding F9.

Arithmetic. Logarithms come from the standard decimal module at 80
significant digits (its ln is correctly rounded, as are +, -, *, /).
Every value compared is at most about 10^33 in size, so its error is
below 10^-40; a sign or a floor counts only when the value is more than
10^-30 from the decision point, and otherwise the program raises.

Routes, both different from the evidence (ball arithmetic, bisection
per height) and from the review (rational atanh series, prefix and
suffix minima with bisect):

- sweep (d <= 20): from the definitions, the integer thresholds
  floor(psi_0(m)) of A(0, m) and the admissibility threshold of each
  window (the least of three floors) are sorted once; one pass over the
  heights in increasing order adds the degrees and windows that fail and
  reads beta_0 and J off running extremes. No monotonicity is assumed.
- direct (d <= 20, single heights): the same thresholds, scanned in full.
- bisect (all depths, spread 1 only): uses the monotonicity of Section 6
  of the proof (spread 1 meets its condition at every d >= 7) and
  certifies both boundary pairs.

Parts: selftest, table, reentry, spread4, control, section6, cross,
lists, interval (entering heights of actual integers, from residues
built bit by bit), brute10 (every integer below 2^21 at depth 10).
"""

import random
import sys
from decimal import ROUND_FLOOR, Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
TOL = Decimal(10) ** -30
LN2 = Decimal(2).ln()
LOG2_3 = Decimal(3).ln() / LN2
HALF = Fraction(1, 2)

TABLE = {
    12: (90, "1.41", "0.93"),
    13: (221, "1.73", "0.82"),
    14: (470, "1.84", "1.09"),
    15: (1041, "2.03", "0.89"),
    16: (2057, "2.01", "1.08"),
    17: (4442, "2.17", "0.89"),
    18: (8647, "2.11", "1.04"),
    19: (15991, "1.95", "1.21"),
    20: (36130, "2.21", "1.00"),
}
TAIL = [32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47]
TAIL += [49, 50, 51, 52, 54, 55, 56, 57, 58, 59]
LISTS = {1000: [20, 22, 25, 26, 27, 28, 29, 30] + TAIL, 10**6: [27, 29] + TAIL}
# finding F9 of the report: (count, first) of heights in (B_max + 1, 3M]
REENTRY = {12: (1, 102), 13: (6, 229), 14: (2, 484), 15: (0, None), 16: (0, None),
           17: (6, 4453), 18: (9, 8657), 19: (14, 15998), 20: (13, 36138)}


def dec(x) -> Decimal:
    """Return a rational number as a Decimal."""
    x = Fraction(x)
    return Decimal(x.numerator) / Decimal(x.denominator)


def log2_int(m: int) -> Decimal:
    """Return log2 m for an integer m >= 1."""
    return Decimal(m).ln() / LN2


def floor_cert(x: Decimal) -> int:
    """Return floor(x), requiring x to be more than TOL from an integer."""
    f = x.to_integral_value(rounding=ROUND_FLOOR)
    if x - f <= TOL or f + 1 - x <= TOL:
        raise ArithmeticError(f"floor not certified: {x}")
    return int(f)


def pos_cert(x: Decimal) -> bool:
    """Return x > 0, requiring |x| > TOL."""
    if x > TOL:
        return True
    if x < -TOL:
        return False
    raise ArithmeticError(f"sign not certified: {x}")


def a_of(d: int) -> int:
    """Return floor(d log2 3) - 2, exactly."""
    return (3**d).bit_length() - 3


class Plat:
    """Depth, slope and spread bound of the claim, in decimal arithmetic."""

    def __init__(self, d: int, rho, delta) -> None:
        """Bind the parameters."""
        self.d, self.big_m, self.a = d, 1 << (d - 6), a_of(d)
        self.lam = d * LOG2_3
        self.delta = dec(delta)
        self.delta_q = Fraction(delta)
        self.g = self.lam - self.a - dec(rho)
        self.cache = {}

    def mlog(self, m: int) -> Decimal:
        """Return (m/2) log2 m, with 0 log2 0 = 0."""
        return Decimal(0) if m <= 1 else Decimal(m) * log2_int(m) / 2

    def psi0(self, m: int) -> Decimal:
        """Return psi_0(m); A(j, m) at integer B reads B < psi_0(m) - g j."""
        if m not in self.cache:
            ht = 1 + self.mlog(m) + (m + 1) * self.delta
            self.cache[m] = (
                self.lam * m - self.g * (2 * m + 1) - self.delta - ht - Decimal(1) / 50
            )
        return self.cache[m]

    def cond_a(self, bp: int, j: int, m: int) -> bool:
        """Return whether A(j, m) holds at height bp."""
        return pos_cert(self.psi0(m) - self.g * j - bp)

    def slack_f(self, bp: int, beta0: int, p: int) -> Decimal:
        """Return the left side minus the right side of (F)."""
        left = bp - 1 + self.g * p - self.delta
        right = 2 + beta0 * self.lam + self.mlog(beta0) + beta0 * self.delta
        return left - right


class Thresholds:
    """Integer thresholds of every degree of window 0 and of every window."""

    def __init__(self, plat: Plat) -> None:
        """Compute floor(psi_0(m)) and the admissibility threshold of each window."""
        self.plat = plat
        big_m = plat.big_m
        self.top0 = (big_m - 1) // 2
        self.t0 = {m: floor_cert(plat.psi0(m)) for m in range(1, self.top0 + 1)}
        # window j (n = M - j >= 7) is admissible at B exactly when B <= w[j]
        self.w = []
        for j in range(big_m - 6):
            n = big_m - j
            low, top = (n - 5) // 2, (n - 1) // 2
            self.w.append(
                min(floor_cert(plat.psi0(m) - plat.g * j) for m in range(low, top + 1))
            )

    def finish(self, bp: int, max_bad: int, min_bad: int) -> tuple:
        """Return (holds, beta0, J, p, slack) from the failing extremes."""
        if min_bad == 0:
            return False, None, None, None, None
        beta0, big_j = max_bad + 1, min_bad - 1
        if 2 * beta0 > self.plat.big_m - 5:
            raise AssertionError("window 0 admissible but beta_0 too large")
        p = big_j + (self.plat.big_m - big_j) // 2
        slack = self.plat.slack_f(bp, beta0, p)
        return pos_cert(slack), beta0, big_j, p, slack

    def direct(self, bp: int) -> tuple:
        """Return the hypotheses at one height by full scans."""
        bad_m = [m for m, t in self.t0.items() if t < bp]
        bad_j = [j for j, t in enumerate(self.w) if t < bp]
        return self.finish(bp, max(bad_m, default=0), min(bad_j, default=len(self.w)))

    def sweep(self, b_end: int) -> dict:
        """Return the hypotheses at every height 9..b_end in one pass."""
        order_m = sorted(self.t0, key=self.t0.get)
        order_j = sorted(range(len(self.w)), key=self.w.__getitem__)
        pm = pj = max_bad = 0
        min_bad = len(self.w)
        out = {}
        for bp in range(9, b_end + 1):
            while pm < len(order_m) and self.t0[order_m[pm]] < bp:
                max_bad = max(max_bad, order_m[pm])
                pm += 1
            while pj < len(order_j) and self.w[order_j[pj]] < bp:
                min_bad = min(min_bad, order_j[pj])
                pj += 1
            out[bp] = self.finish(bp, max_bad, min_bad)
        return out


def bisect_route(plat: Plat, bp: int) -> tuple:
    """Return (holds, beta0, J, p, slack) using the monotonicity of Section 6."""
    big_m = plat.big_m
    bound = (LOG2_3 - HALF_D) * plat.d - 4
    if not plat.delta <= bound:
        raise ValueError("monotonicity condition of Section 6 not met")

    def adm(j: int) -> bool:
        low = (big_m - j - 5) // 2
        return low >= 1 and plat.cond_a(bp, j, low)

    if not adm(0):
        return False, None, None, None, None
    top0 = (big_m - 1) // 2
    lo, hi = 1, top0
    while lo < hi:
        mid = (lo + hi) // 2
        if plat.cond_a(bp, 0, mid):
            hi = mid
        else:
            lo = mid + 1
    beta0 = lo
    if not plat.cond_a(bp, 0, beta0) or (beta0 > 1 and plat.cond_a(bp, 0, beta0 - 1)):
        raise AssertionError("beta_0 boundary not certified")
    lo, hi = 0, big_m - 7
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if adm(mid):
            lo = mid
        else:
            hi = mid - 1
    big_j = lo
    if not adm(big_j) or (big_j < big_m - 7 and adm(big_j + 1)):
        raise AssertionError("J boundary not certified")
    p = big_j + (big_m - big_j) // 2
    slack = plat.slack_f(bp, beta0, p)
    return pos_cert(slack), beta0, big_j, p, slack


HALF_D = Decimal(1) / 2


def within(value: Decimal, shown: str) -> bool:
    """Return whether value rounds to the two-decimal display, with margin."""
    gap = abs(value - Decimal(shown))
    return gap < Decimal(1) / 200 - TOL


def part_selftest() -> bool:
    """Check the logarithms against exact integer facts."""
    ok = all(floor_cert(d * LOG2_3) == (3**d).bit_length() - 1 for d in range(1, 200))
    ok &= Fraction(2, 3) < Fraction(str(LN2)) < Fraction(6932, 10000)
    ok &= all(abs(log2_int(1 << k) - k) < TOL for k in (1, 7, 53, 200))
    ok &= 13 * LOG2_3 < 21
    # Section 6: the condition holds for spread 1 from d = 7 and spread 4 from d = 8 only
    cond = [(LOG2_3 - HALF_D) * d - 4 for d in (7, 8)]
    ok &= cond[0] >= 1 and cond[0] < 4 and cond[1] >= 4
    print(f"selftest: floors of d log2 3 for d < 200, ln 2 bounds, Section 6 constants: {ok}")
    return ok


SWEEPS = {}


def table_sweep(d: int, delta) -> tuple:
    """Return the thresholds and the sweep over 9..3M+2 for slope 1/2."""
    key = (d, Fraction(delta))
    if key not in SWEEPS:
        thr = Thresholds(Plat(d, HALF, delta))
        SWEEPS[key] = (thr, thr.sweep(3 * thr.plat.big_m + 2))
    return SWEEPS[key]


def first_run_end(res: dict) -> int | None:
    """Return the largest B with the hypotheses at every height 9..B."""
    bp = 9
    while res[bp][0]:
        bp += 1
    return None if bp == 9 else bp - 1


def part_table() -> bool:
    """The card's table for spread 1, with B_max/M and B_max/(gM)."""
    ok = True
    below = []
    for d, (shown, ratio_text, lam_text) in TABLE.items():
        thr, res = table_sweep(d, 1)
        plat = thr.plat
        b_max = first_run_end(res)
        fails_next = not res[b_max + 1][0]
        ratio = Decimal(b_max) / plat.big_m
        lam = Decimal(b_max) / (plat.g * plat.big_m)
        if lam < 1 - TOL:
            below.append(d)
        good = b_max == shown and fails_next and within(ratio, ratio_text)
        good &= within(lam, lam_text)
        ok &= good
        print(
            f"  d={d}: B_max={b_max} (card {shown}), fails at B_max+1: {fails_next},"
            f" B_max/M={ratio:.4f} (card {ratio_text}),"
            f" B_max/(gM)={lam:.4f} (card {lam_text}) -> {'ok' if good else 'MISMATCH'}"
        )
    ok &= below == [12, 13, 15, 17]
    print(f"table: depths with B_max/(gM) < 1: {below}; all rows match the card: {ok}")
    return ok


def part_reentry() -> bool:
    """Finding F9: heights above B_max, up to 3M, where the hypotheses hold again."""
    ok = True
    for d in TABLE:
        thr, res = table_sweep(d, 1)
        b_max = first_run_end(res)
        again = [bp for bp in range(b_max + 2, 3 * thr.plat.big_m + 1) if res[bp][0]]
        got = (len(again), again[0] if again else None)
        ok &= got == REENTRY[d]
        gaps = [again[0] - b_max] if again else []
        print(f"  d={d}: hold again above B_max={b_max} at {again}"
              f" (report: {REENTRY[d][0]} from {REENTRY[d][1]}); first gap {gaps}")
    thr, res = table_sweep(12, 1)
    for bp in (90, 91, 101, 102, 103):
        holds, beta0, big_j, p, slack = res[bp]
        print(f"  d=12 B={bp}: beta0={beta0} J={big_j} p={p} slack(F)={slack:.3f} -> {holds}")
    ok &= res[102][:4] == (True, 8, 34, 49)
    print(f"reentry: F9 reproduced: {ok}")
    return ok


def part_spread4() -> bool:
    """Spread 4, slope 1/2: B_max below g M at d = 14..20."""
    ok = True
    for d in range(14, 21):
        thr, res = table_sweep(d, 4)
        b_max = first_run_end(res)
        gm = thr.plat.g * thr.plat.big_m
        below = b_max is not None and Decimal(b_max) < gm - TOL
        ok &= below
        print(f"  d={d}: B_max={b_max}, gM={gm:.1f}, below: {below}")
    print(f"spread4: B_max below gM at every d = 14..20: {ok}")
    return ok


def part_control() -> bool:
    """Spread M/4: A(0, floor((M-5)/2)) fails at B = 9 for d = 12..60."""
    ok = True
    for d in range(12, 61):
        big_m = 1 << (d - 6)
        plat = Plat(d, HALF, Fraction(big_m, 4))
        ok &= not plat.cond_a(9, 0, (big_m - 5) // 2)
        if d >= 13:
            ok &= (1 << (d - 8)) > d * LOG2_3
    print(f"control: spread M/4 fails A(0, floor((M-5)/2)) at B = 9, d = 12..60: {ok}")
    return ok


def part_section6() -> bool:
    """d = 20, spread 22, B = 9: A(0, m) is not monotone; the two definitions differ."""
    plat = Plat(20, HALF, 22)
    top0 = (plat.big_m - 1) // 2
    holds = [m for m in range(1, top0 + 1) if plat.cond_a(9, 0, m)]
    interval = holds == list(range(holds[0], holds[-1] + 1))
    beta_def = 1 + max(m for m in range(1, top0 + 1) if m not in set(holds))
    adm_def = 2 * beta_def <= plat.big_m - 5
    adm_simple = 2 * holds[0] <= plat.big_m - 5
    bound = (LOG2_3 - HALF_D) * 20 - 4
    ok = interval and (holds[0], holds[-1]) == (18, 1473)
    ok &= beta_def == 8192 and not adm_def and adm_simple and plat.delta > bound
    print(
        f"section6: A(0, m) holds exactly for m in [{holds[0]}, {holds[-1]}]"
        f" (an interval: {interval}); beta_0 by definition {beta_def}, admissible"
        f" {adm_def}; least m {holds[0]}, admissible by the simpler definition"
        f" {adm_simple}; condition bound {bound:.3f}: {ok}"
    )
    return ok


def part_cross() -> bool:
    """Compare the sweep with the bisection route at every height, d = 9..16."""
    pairs = bad = 0
    for d in range(9, 17):
        thr = Thresholds(Plat(d, HALF, 1))
        res = thr.sweep(3 * thr.plat.big_m + 2)
        for bp, r in res.items():
            pairs += 1
            bad += r[:4] != bisect_route(thr.plat, bp)[:4]
    print(f"cross: sweep and bisection, d = 9..16, B = 9..3M+2: {pairs} heights, {bad} differ")
    return pairs > 0 and bad == 0


def entering(l0: int, d: int) -> list[int]:
    """Return the heights a seed of l0 >= 1000 bits can have at plateau d."""
    c3, rat = 6, Fraction(-a_of(6))
    for dd in range(7, d):
        c3 += (1 << (dd - 6)) * dd
        rat -= (1 << (dd - 6)) * (a_of(dd) + HALF)
    f = floor_cert(l0 + c3 * LOG2_3 + dec(rat))
    # the interval (x - 2, x + 2^(2-l0)/ln 2) with x = l0 + S_d; the upper
    # excess is below 10^-300, far inside the certified distance TOL
    return [f - 1, f, f + 1]


def s_d(d: int) -> Decimal:
    """Return S_d of Section 7 of the proof."""
    total = 6 * LOG2_3 - a_of(6)
    for dd in range(7, d):
        total += (1 << (dd - 6)) * (dd * LOG2_3 - a_of(dd) - HALF_D)
    return total


def part_lists() -> bool:
    """The two depth lists, d = 9..60, with a cross-check at d <= 20."""
    ok = True
    for l0, card in LISTS.items():
        good, cross = [], 0
        for d in range(9, 61):
            plat = Plat(d, HALF, 1)
            heights = entering(l0, d)
            results = [bisect_route(plat, bp) for bp in heights]
            if d <= 20:
                thr = Thresholds(plat)
                for bp, r in zip(heights, results):
                    if thr.direct(bp)[:4] != r[:4]:
                        raise AssertionError(f"routes differ at d={d}, B={bp}")
                    cross += 1
            if all(r[0] for r in results):
                good.append(d)
            if (l0, d) in ((1000, 20), (10**6, 27)):
                print(f"  L0={l0} d={d}: heights {heights},"
                      f" (beta0, J, p) {[r[1:4] for r in results]}")
        same = good == card
        ok &= same
        print(f"lists: L0={l0}: passing depths {good}; card list matches: {same};"
              f" {cross} heights cross-checked at d <= 20")
    return ok


def member(d: int, rng: random.Random) -> list[tuple[int, int]]:
    """Return (depth, letter) of the runs before and through plateau d."""
    runs = [(6, rng.randint(0, 1))]
    for dd in range(7, d + 1):
        for _ in range(1 << (dd - 7)):
            pair = rng.choice(((0, 1), (1, 0)))
            runs += [(dd, pair[0]), (dd, pair[1])]
    return runs


def residue(parities: list[int]) -> int:
    """Return the least y >= 0 whose T-orbit begins with the parities, bit by bit."""
    y, odd, c = 0, 0, 0
    for k, v in enumerate(parities):
        # T^k(y) = (3^odd y + c) / 2^k when the first k parities match
        if ((3**odd * y + c) >> k) % 2 != v:
            y += 1 << k
        if v:
            odd, c = odd + 1, 3 * c + (1 << k)
    return y


def part_interval() -> bool:
    """Section 7 on actual integers: log2(entering value) - L0 - S_d lies in (-2, 0]."""
    rng = random.Random(29112026)
    ok, gaps, cases = True, [], 0
    for d in (9, 10, 11, 12):
        for _ in range(3):
            runs = member(d, rng)
            parities = []
            for dd, b in runs:
                parities += [1] * dd + [0] * (a_of(dd) - dd + b)
            r = residue(parities)
            length = len(parities)
            for extra in (1000, 2500):
                y = r + ((rng.getrandbits(extra) | (1 << extra)) << length)
                l0 = y.bit_length()
                first = (1 << (d - 6)) - 1
                v, pos = y, 0
                for j, (dd, b) in enumerate(runs):
                    if j == first:
                        entering_value = v
                    for k in range(a_of(dd) + b):
                        if v % 2 != parities[pos]:
                            raise AssertionError("orbit does not follow the member")
                        v = (3 * v + 1) // 2 if v % 2 else v // 2
                        pos += 1
                t = Decimal(entering_value).ln() / LN2 - l0 - s_d(d)
                gaps.append(t)
                cases += 1
                ok &= -2 < t < TOL and entering_value.bit_length() in entering(l0, d)
    print(f"interval: {cases} actual seeds; log2(entering) - L0 - S_d in"
          f" [{min(gaps):.4f}, {max(gaps):.4f}], inside (-2, 0] and B in range: {ok}")
    return ok


def part_brute10() -> bool:
    """Depth 10: no integer below 2^21 follows any plateau word of 16 blocks."""
    d, big_m = 10, 16
    big_g = a_of(d) - d
    count = 0
    for y in range((1 << d) - 1, 1 << 21, 1 << d):
        v, alive = y, True
        for i in range(big_m):
            for _ in range(d):
                if v % 2 == 0:
                    alive = False
                    break
                v = (3 * v + 1) // 2
            if not alive:
                break
            zeros = 0
            while v % 2 == 0 and zeros <= big_g + 1:
                v //= 2
                zeros += 1
            if (i < big_m - 1 and zeros not in (big_g, big_g + 1)) or zeros < big_g:
                alive = False
                break
        count += alive
    print(f"brute10: integers below 2^21 that follow a whole plateau word at d = 10: {count}")
    return count == 0


def main() -> int:
    """Run the chosen parts and return the exit status."""
    parts = {
        "selftest": part_selftest,
        "table": part_table,
        "reentry": part_reentry,
        "spread4": part_spread4,
        "control": part_control,
        "section6": part_section6,
        "cross": part_cross,
        "lists": part_lists,
        "interval": part_interval,
        "brute10": part_brute10,
    }
    ok = True
    for name in sys.argv[1:] or list(parts):
        res = parts[name]()
        print(f"[{'ok' if res else 'FAIL'}] {name}")
        ok &= res
    print("ALL PARTS PASS" if ok else "SOME PART FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
