#!/usr/bin/env python3
"""Independent recomputation of the numbers on the L13487 card.

Route. Every inequality A(j, m) is rewritten as B < psi_j(m) with
psi_j(m) = d log2(3) m - g (j + 2m + 1) - Delta - ht(m) - 1/50, and
psi_j(m) is enclosed by the exact rational intervals of exact.py (own
atanh series, no floating point, no ball library). Since psi_j(m) is
irrational, A(j, m) holds at an integer B exactly when
B <= floor(psi_j(m)).

Definition route (depths up to 20): for window 0 the integer
thresholds floor(psi_0(m)), m = 1..floor((M-1)/2), and their suffix
minima give beta_0(B) for every B at once: beta_0(B) is the least m0
with B <= min over m0 <= m <= floor((M-1)/2) of floor(psi_0(m)).
Window j is admissible exactly when beta_j <= floor((n_j - 5)/2),
that is when A(j, m) holds for every m from floor((n_j-5)/2) to
floor((n_j-1)/2) (three degrees); its threshold is the minimum of three
floors, and the prefix minima of these thresholds give J(B) for every
B at once. Nothing here assumes that A(j, m) is monotone in m.

Certified-boundary route (all depths, used for d > 20): with Delta = 1
the function phi(m) = psi_0(m) + const increases (proof, Section 6,
re-derived by the reviewer), so beta_0 is certified by exhibiting m*
with A(0, m*) and not A(0, m* - 1), and J by exhibiting j* with window
j* admissible and window j* + 1 not. Candidates come from
floating-point iterations (Newton for beta_0, regula falsi for J);
only the exact certificates count. The two routes are compared at
every height 9..3M+2 for d = 9..16 and at every listed seed height
for d <= 20.

Parts: table (the card's table and the spread-4 sentence), control
(spread M/4), lists (the two depth lists), section7 (the entering
height interval on actual integers), cross (the two routes), reentry
(heights above B_max at d = 12), section6 (a spread where the simpler
thresholds differ). Add --verbose to print every depth of the lists.
"""

import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Fr
from math import log, log2

from exact import (
    LOG2_3,
    add,
    const,
    floor_certified,
    mlogm_half,
    positive_certified,
    scale,
    self_test,
    sign_certified,
    sub,
)

HALF = Fr(1, 2)
VERBOSE = "--verbose" in sys.argv


def a_of(d: int) -> int:
    """Return floor(d log2 3) - 2, exactly."""
    return (3**d).bit_length() - 1 - 2


class Setting:
    """Depth d, slope rho and spread bound Delta, with exact enclosures."""

    def __init__(self, d: int, rho: Fr, delta: Fr) -> None:
        """Bind the parameters."""
        self.d, self.rho, self.delta = d, Fr(rho), Fr(delta)
        self.big_m = 1 << (d - 6)
        self.a = a_of(d)
        self.lam = scale(d, LOG2_3)  # d log2 3
        self.g = sub(self.lam, const(self.a + self.rho))

    def ht(self, m: int):
        """Return ht(m) = 1 + (m/2) log2 m + (m+1) Delta."""
        return add(const(1 + (m + 1) * self.delta), mlogm_half(m))

    def psi(self, j: int, m: int):
        """Return psi_j(m); A(j, m) at integer B is B < psi_j(m)."""
        left = scale(m, self.lam)
        right = add(scale(j + 2 * m + 1, self.g), self.ht(m))
        return sub(left, add(right, const(self.delta + Fr(1, 50))))

    def cond_a(self, bp: int, j: int, m: int) -> bool:
        """Return whether A(j, m) holds at entering height bp (certified)."""
        return positive_certified(sub(self.psi(j, m), const(bp)))

    def cond_f(self, bp: int, beta0: int, p: int) -> bool:
        """Return whether (F) holds (certified)."""
        left = add(const(bp - 1 - self.delta), scale(p, self.g))
        right = add(
            add(const(2 + beta0 * self.delta), scale(beta0, self.lam)), mlogm_half(beta0)
        )
        return sign_certified(sub(left, right))


class DefinitionRoute:
    """Thresholds of every window from the definitions, for all B at once."""

    def __init__(self, st: Setting) -> None:
        """Compute the integer thresholds and their prefix and suffix minima."""
        self.st = st
        big_m = st.big_m
        self.top0 = (big_m - 1) // 2
        psi0 = [None] + [st.psi(0, m) for m in range(1, self.top0 + 1)]
        self.psi0 = psi0
        t0 = [None] + [floor_certified(psi0[m]) for m in range(1, self.top0 + 1)]
        # suffix minima: sm[m0] = min of t0[m0..top0]; sm[top0 + 1] = +infinity
        inf = float("inf")
        sm = [inf] * (self.top0 + 2)
        for m in range(self.top0, 0, -1):
            sm[m] = min(t0[m], sm[m + 1])
        self.sm = sm
        # window thresholds and prefix minima
        adm = []
        for j in range(big_m):
            n = big_m - j
            top, low = (n - 1) // 2, (n - 5) // 2
            if low < 1:
                break
            shift = scale(j, st.g)
            adm.append(min(floor_certified(sub(psi0[m], shift)) for m in range(low, top + 1)))
        prefix, run = [], inf
        for thr in adm:
            run = min(run, thr)
            prefix.append(run)
        self.prefix = prefix
        self.adm = adm
        # for bisect on a nonincreasing list
        self.neg_prefix = [-x for x in prefix]
        self.sm_list = sm[1:]

    def hypotheses(self, bp: int):
        """Return (holds, beta0, J, p) at entering height bp."""
        if not self.prefix or bp > self.prefix[0]:
            return False, None, None, None
        # beta0: least m0 >= 1 with bp <= sm[m0]; sm is nondecreasing in m0
        beta0 = bisect_left(self.sm_list, bp) + 1
        # J: largest j with bp <= prefix[j]; prefix is nonincreasing in j
        big_j = bisect_right(self.neg_prefix, -bp) - 1
        p = big_j + (self.st.big_m - big_j) // 2
        return self.st.cond_f(bp, beta0, p), beta0, big_j, p

    def b_max(self) -> int | None:
        """Return the largest B with the hypotheses at every B from 9 to B."""
        bp = 9
        while self.hypotheses(bp)[0]:
            bp += 1
        return None if bp == 9 else bp - 1


class BoundaryRoute:
    """Certified thresholds under the monotonicity proved for this spread."""

    def __init__(self, st: Setting) -> None:
        """Bind the setting and its floating-point model for candidates."""
        self.st = st
        self.lam_f = st.d * log2(3)
        self.g_f = self.lam_f - st.a - float(st.rho)
        self.delta_f = float(st.delta)

    def psi_f(self, j: float, m: float) -> float:
        """Return a floating-point model of psi_j(m) (candidates only)."""
        hl = 1 + (m / 2) * log2(m) + (m + 1) * self.delta_f if m > 0 else 1 + self.delta_f
        return self.lam_f * m - self.g_f * (j + 2 * m + 1) - self.delta_f - hl - 0.02

    def admissible(self, bp: int, j: int) -> bool:
        """Return admissibility of window j (valid when phi increases)."""
        low = (self.st.big_m - j - 5) // 2
        return low >= 1 and self.st.cond_a(bp, j, low)

    def beta0(self, bp: int) -> int:
        """Return beta_0, certified by its boundary pair."""
        top = (self.st.big_m - 1) // 2
        x = 2.0
        for _ in range(200):
            dpsi = (
                self.lam_f - 2 * self.g_f - 0.5 * log2(x) - 0.5 / log(2) - self.delta_f
            )
            x = min(max(x - (self.psi_f(0, x) - bp) / dpsi, 1.0), float(top))
        m = max(1, min(top, int(x)))
        steps = 0
        while m <= top and not self.st.cond_a(bp, 0, m):
            m += 1
            steps += 1
        while m > 1 and self.st.cond_a(bp, 0, m - 1):
            m -= 1
            steps += 1
        if steps > 10000:
            raise RuntimeError("candidate far from the boundary")
        return m  # top + 1 when A(0, top) fails

    def big_j(self, bp: int) -> int:
        """Return J, certified by its boundary pair (window 0 must be admissible)."""
        big_m = self.st.big_m
        last = big_m - 7

        def h(j: float) -> float:
            return self.psi_f(j, (big_m - j - 5) / 2) - bp

        lo_f, hi_f = 0.0, float(last)
        f_lo, f_hi = h(lo_f), h(hi_f)
        if f_hi > 0:
            cand = last
        elif f_lo <= 0:
            cand = 0
        else:
            side = 0
            for _ in range(500):  # Illinois regula falsi on the float model
                mid = (lo_f * f_hi - hi_f * f_lo) / (f_hi - f_lo)
                f_mid = h(mid)
                if f_mid > 0:
                    lo_f, f_lo = mid, f_mid
                    if side == 1:
                        f_hi /= 2
                    side = 1
                else:
                    hi_f, f_hi = mid, f_mid
                    if side == -1:
                        f_lo /= 2
                    side = -1
                if hi_f - lo_f < 0.5 or f_mid == 0:
                    break
            cand = int(mid)
        j = max(0, min(last, cand))
        steps = 0
        while j + 1 <= last and self.admissible(bp, j + 1):
            j += 1
            steps += 1
        while j > 0 and not self.admissible(bp, j):
            j -= 1
            steps += 1
        if steps > 10000:
            raise RuntimeError("candidate far from the boundary")
        if not self.admissible(bp, j):
            raise RuntimeError("window 0 not admissible")
        return j

    def hypotheses(self, bp: int):
        """Return (holds, beta0, J, p) at entering height bp."""
        if not self.admissible(bp, 0):
            return False, None, None, None
        beta0 = self.beta0(bp)
        big_j = self.big_j(bp)
        p = big_j + (self.st.big_m - big_j) // 2
        return self.st.cond_f(bp, beta0, p), beta0, big_j, p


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
LISTS = {
    1000: [20, 22] + list(range(25, 31)),
    10**6: [27, 29],
}
TAIL = list(range(32, 36)) + list(range(37, 43)) + list(range(44, 48))
TAIL += list(range(49, 53)) + list(range(54, 60))
for key in LISTS:
    LISTS[key] = LISTS[key] + TAIL


_ROUTES: dict[tuple, DefinitionRoute] = {}


def definition_route(d: int, rho: Fr, delta: Fr) -> DefinitionRoute:
    """Return the (cached) definition route of a setting."""
    key = (d, Fr(rho), Fr(delta))
    if key not in _ROUTES:
        _ROUTES[key] = DefinitionRoute(Setting(d, rho, delta))
    return _ROUTES[key]


def fmt(x, digits: int = 4) -> str:
    """Return the midpoint of an interval to a few decimals."""
    mid = (x[0] + x[1]) / 2
    return f"{float(mid):.{digits}f}"


def rounds_to(x, shown: str) -> bool:
    """Return whether every value of x rounds to the two-decimal display."""
    target = Fr(shown)
    return target - Fr(1, 200) <= x[0] and x[1] < target + Fr(1, 200)


def part_table() -> bool:
    """Recompute the table (Delta = 1) and the Delta = 4 sentence."""
    ok = True
    print("Table, rho = 1/2, Delta = 1 (definition route)")
    lam_below = []
    for d, (shown, ratio_text, lam_text) in TABLE.items():
        route = definition_route(d, HALF, Fr(1))
        st = route.st
        b_max = route.b_max()
        holds_at = [route.hypotheses(bp)[0] for bp in range(9, b_max + 1)]
        fails_next = not route.hypotheses(b_max + 1)[0]
        ratio = (Fr(b_max, st.big_m), Fr(b_max, st.big_m))
        gm = scale(st.big_m, st.g)
        lam = (Fr(b_max) / gm[1], Fr(b_max) / gm[0])
        if lam[1] < 1:
            lam_below.append(d)
        # where else do the hypotheses hold, up to 3M?
        again = [
            bp for bp in range(b_max + 2, 3 * st.big_m + 1) if route.hypotheses(bp)[0]
        ]
        _, beta0, big_j, p = route.hypotheses(b_max)
        good = (
            b_max == shown
            and all(holds_at)
            and fails_next
            and rounds_to(ratio, ratio_text)
            and rounds_to(lam, lam_text)
        )
        ok &= good
        print(
            f"  d={d} M={st.big_m} B_max={b_max} (card {shown})"
            f" B_max/M={fmt(ratio)} (card {ratio_text})"
            f" B_max/(gM)={fmt(lam)} (card {lam_text})"
            f" at B_max: beta0={beta0} J={big_j} p={p};"
            f" hold again in (B_max+1, 3M]: {len(again)} heights"
            f"{' from ' + str(again[0]) if again else ''} -> {'ok' if good else 'MISMATCH'}"
        )
    print(f"  depths with B_max/(gM) < 1: {lam_below}")
    ok &= lam_below == [12, 13, 15, 17]
    print("Delta = 4, rho = 1/2 (definition route)")
    for d in range(14, 21):
        route = definition_route(d, HALF, Fr(4))
        st = route.st
        b_max = route.b_max()
        gm = scale(st.big_m, st.g)
        below = b_max is not None and Fr(b_max) < gm[0]
        ok &= below
        print(f"  d={d} B_max={b_max} gM={fmt(gm, 1)} below: {below}")
    return ok


def part_control() -> bool:
    """Spread M/4: A(0, floor((M-5)/2)) fails at B = 9, d = 12..60."""
    ok = True
    worst = None
    for d in range(12, 61):
        big_m = 1 << (d - 6)
        st = Setting(d, HALF, Fr(big_m, 4))
        low = (big_m - 5) // 2
        fails = not st.cond_a(9, 0, low)
        ok &= fails
        margin = sub(st.psi(0, low), const(9))
        if worst is None or margin[1] > worst[1][1]:
            worst = (d, margin)
        if d >= 13:
            ok &= Fr(1 << (d - 8)) > scale(d, LOG2_3)[1]
    print(
        f"Control Delta = M/4: A(0, floor((M-5)/2)) fails at B = 9 for d = 12..60: {ok};"
        f" largest psi - 9 at d = {worst[0]}: {fmt(worst[1], 2)};"
        f" 2^(d-8) > d log2 3 for d = 13..60 checked"
    )
    return ok


def entering_heights(l0: int, d: int) -> list[int]:
    """Return every B a seed of l0 bits can have entering plateau d (Section 7)."""
    c3 = Fr(6)
    rat = Fr(-a_of(6))
    for dd in range(7, d):
        c3 += (1 << (dd - 6)) * dd
        rat -= (1 << (dd - 6)) * (a_of(dd) + HALF)
    s_d = add(scale(c3, LOG2_3), const(rat))
    total = add(s_d, const(l0))
    f = floor_certified(total)
    # 2^(2-l0)/ln 2 < 6 * 2^-l0 <= 2^-900 for l0 >= 1000
    if not total[1] + Fr(1, 1 << 900) < f + 1:
        raise ArithmeticError("upper end of the entering interval not certified")
    return list(range(f - 1, f + 2))


def part_lists() -> bool:
    """Recompute the two depth lists, d = 9..60."""
    ok = True
    for l0, card in LISTS.items():
        good = []
        cross = 0
        for d in range(9, 61):
            st = Setting(d, HALF, Fr(1))
            heights = entering_heights(l0, d)
            boundary = BoundaryRoute(st)
            results = [boundary.hypotheses(bp) for bp in heights]
            if d <= 20:
                definition = definition_route(d, HALF, Fr(1))
                for bp, res in zip(heights, results):
                    other = definition.hypotheses(bp)
                    if other[:4] != res[:4]:
                        raise RuntimeError(f"routes disagree at d={d}, B={bp}")
                    cross += 1
            if all(r[0] for r in results):
                good.append(d)
            if VERBOSE:
                shown = ", ".join(
                    f"B={bp}: {'holds' if r[0] else 'fails'}"
                    + (
                        f" (beta0={r[1]}, J={r[2]}, p={r[3]})"
                        if r[1] is not None
                        else " (window 0 not admissible)"
                    )
                    for bp, r in zip(heights, results)
                )
                print(f"  L0={l0} d={d}: {shown}")
        same = good == card
        ok &= same
        print(
            f"Seeds of {l0} bits: passing depths {good}; card list matches: {same};"
            f" {cross} (d, B) pairs cross-checked against the definition route"
        )
    return ok


def member_runs(d: int, rng) -> list[tuple[int, int]]:
    """Return (depth, letter) of runs 0 .. 2^(d-5)-2 of a member with pair plateau words 7..d."""
    runs = [(6, rng.randint(0, 1))]
    for dd in range(7, d + 1):
        for _ in range(1 << (dd - 7)):
            runs += [(dd, 1), (dd, 0)] if rng.randint(0, 1) else [(dd, 0), (dd, 1)]
    return runs


def least_follower(runs: list[tuple[int, int]]) -> tuple[int, int]:
    """Return (r, L): the integers whose T-orbit begins with the runs are r mod 2^L."""
    r, length, x, odd = 0, 0, 0, 0
    for dd, b in runs:
        a = a_of(dd)
        w = a + b
        mod = 1 << w
        target = (pow(3, -dd, 1 << (a - dd + b)) << dd) - 1
        t = ((target - x) * pow(3, -odd, mod)) % mod
        r += t << length
        x2 = x + t * 3**odd
        num = 3**dd * x2 + 3**dd - 2**dd
        if num % mod:
            raise AssertionError("block identity failed")
        x, length, odd = num >> w, length + w, odd + dd
    return r, length


def part_section7() -> bool:
    """Check the entering-height interval of Section 7 on actual integers."""
    import random

    rng = random.Random(13487)
    ok = True
    cases = 0
    for d in (10, 11, 12, 13):
        for _ in range(4):
            runs = member_runs(d, rng)
            r, length = least_follower(runs)
            for extra in (1000, 1500, 4000):
                y = r + (rng.getrandbits(extra) | (1 << extra)) * (1 << length)
                l0 = y.bit_length()
                # simulate T step by step through plateaus 6 .. d
                v = y
                entering = None
                first_of_d = (1 << (d - 6)) - 1
                for j, (dd, b) in enumerate(runs):
                    if j == first_of_d:
                        entering = v
                    for step in range(a_of(dd) + b):
                        if (v % 2 == 1) != (step < dd):
                            raise AssertionError("orbit does not follow the member")
                        v = (3 * v + 1) // 2 if v % 2 else v // 2
                bp = entering.bit_length()
                heights = entering_heights(l0, d)
                cases += 1
                ok &= heights[0] <= bp <= heights[-1]
    print(f"Section 7: entering heights of {cases} actual integers lie in the computed range: {ok}")
    return ok and cases > 0


def part_cross() -> bool:
    """Compare the two routes at every height 9..3M+2 for d = 9..16 (Delta = 1)."""
    pairs = bad = 0
    for d in range(9, 17):
        definition = definition_route(d, HALF, Fr(1))
        boundary = BoundaryRoute(definition.st)
        for bp in range(9, 3 * definition.st.big_m + 3):
            pairs += 1
            bad += definition.hypotheses(bp) != boundary.hypotheses(bp)
    print(f"Cross-check of the two routes, d = 9..16, B = 9..3M+2: {pairs} heights, {bad} differ")
    return pairs > 0 and bad == 0


def part_reentry() -> bool:
    """Show why the hypotheses hold again above B_max at d = 12 (Delta = 1)."""
    route = definition_route(12, HALF, Fr(1))
    st = route.st
    for bp in range(88, 105):
        holds, beta0, big_j, p = route.hypotheses(bp)
        if beta0 is None:
            print(f"  d=12 B={bp}: window 0 not admissible")
            continue
        left = add(const(bp - 1 - st.delta), scale(p, st.g))
        right = add(add(const(2 + beta0 * st.delta), scale(beta0, st.lam)), mlogm_half(beta0))
        print(
            f"  d=12 B={bp}: beta0={beta0} J={big_j} p={p}"
            f" (F) slack={fmt(sub(left, right), 3)} -> {'holds' if holds else 'fails'}"
        )
    return True


def part_section6() -> bool:
    """Exhibit a spread where A(0, m) is not monotone and the simpler thresholds differ."""
    d, delta, bp = 20, Fr(22), 9
    route = definition_route(d, HALF, delta)
    st = route.st
    top = route.top0
    holds = [st.cond_a(bp, 0, m) for m in range(1, top + 1)]
    first = holds.index(True) + 1 if True in holds else None
    last = top - holds[::-1].index(True) if True in holds else None
    beta_def = bisect_left(route.sm_list, bp) + 1
    adm_def = bool(route.prefix) and bp <= route.prefix[0]
    simple_adm = first is not None and 2 * first <= st.big_m - 5
    print(
        f"Section 6: d={d}, rho=1/2, Delta={delta}, B={bp}: A(0, m) holds exactly for"
        f" m in [{first}, {last}] of [1, {top}]; least m with A(0, m) = {first};"
        f" window 0 admissible by the definition: {adm_def} (beta_0 = {beta_def});"
        f" by the simpler definition: {simple_adm}"
    )
    # the stated sufficient condition is false here, as it must be
    bound = add(scale(d, LOG2_3), const(-Fr(d, 2) - 4))
    return (not adm_def) and simple_adm and delta > bound[1]


def main() -> int:
    """Run every part and return the exit status."""
    self_test()
    parts = {
        "table": part_table,
        "control": part_control,
        "lists": part_lists,
        "section7": part_section7,
        "cross": part_cross,
        "reentry": part_reentry,
        "section6": part_section6,
    }
    chosen = [x for x in sys.argv[1:] if x != "--verbose"] or list(parts)
    ok = True
    for name in chosen:
        res = parts[name]()
        print(f"[{'ok' if res else 'FAIL'}] {name}")
        ok &= res
    print("ALL PARTS PASS" if ok else "SOME PART FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
