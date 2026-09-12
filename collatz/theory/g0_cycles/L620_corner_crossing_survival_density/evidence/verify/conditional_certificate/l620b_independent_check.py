#!/usr/bin/env python3
"""Independent check of L620 part (B): the displacement identity and the
conditional crossing certificate, as applied to actual first-order
candidates read from their own odd orbits.

Reviewer keeper leg for the focused review of L620 part (B) at frozen
revision ff6c9f2dc4fef9b086b544c458139bb2a8865095. Standard library only;
every decision is exact integer or Fraction arithmetic.

Conventions (L2, L369, L620 at the pin). Shortcut map T; on odd x the odd
map x -> (3x+1)/2^a with letter a = v_2(3x+1) >= 1. A cell (K, A) has K odd
steps, A halvings, Delta = 2^A - 3^K > 0, N = 3^K - 2^K, F = N/Delta,
q = 2/3, G(j) = 2^j 3^(K-j) - 2^K. Band edges b_r = floor(F(1+q^r)), band
r = (b_(r+1), b_r]; first-order candidates x == -1 mod 2^(r+1). For a word
w = (a_1..a_K): c_j = a_1+..+a_j, S(w) = sum_(j=0)^(K-1) 3^(K-1-j) 2^(c_j),
excess d_j = c_j - j, level crossing s_t = min{j >= 1 : d_j >= t}. L620's
crossing jumps (j_i, delta_i) are the letter positions with a_j >= 2 and
delta = a_j - 1; D_nu = sum delta_i, E_nu = j_nu - r,
alpha_nu = sum 2^(D_(i-1)) (2^(delta_i)-1) q^(E_i), beta_nu likewise
without q, P_nu likewise with G(j_i).

Routes and the bug class each excludes
  Route J (jump route, mine): letters read by simulating x's own odd orbit;
    jumps read off the letters; P_nu summed over jumps with G. Excludes a
    wrong closed-form 2-adic jump formula (the author's `sig`).
  Route L (level route, L369 section 2): the same word's excess sequence
    d_j, crossing times s_t, and sum_(t<=D_nu) 2^(t-1) G(s_t). Excludes an
    off-by-one in jump position or a wrong jump-to-level bookkeeping; also
    verifies P_nu <= S(w_K) - N (the truncation the "hence" relies on).
  Route W (word route, L2's equation): every admissible position set with
    q_1 = 0 at small cells, x = rho/Delta kept when a positive integer.
    This is the complete list of odd-start cycle elements at the cell and
    is generated from words to x, the opposite direction from the
    certificate. Excludes a false exclusion of a real cycle element.
  Route O (orbit-return route): iterate the odd map K times from x and test
    return to x with exactly A halvings. Excludes a false exclusion
    independently of any word bookkeeping.

Legs (each with a planted failing input, see --mutate)
  1 identity      P_nu - N q^r == 2^K((3/2)^(K-r)(alpha_nu-1) - (beta_nu-q^r)),
                  exact, at every (cell, r, x, nu) instance (jumps by route J).
  2 level         Route J P_nu == route L truncated sum; when j_nu <= K-1,
                  P_nu <= S(w_K) - N; when j_nu >= K, H_nu fails.
  3 threshold     H_nu <=> 3^(K-r) >= (2^D-1) 3^E 2^(K-r) (exact form of the
                  log inequality); equality never occurs for K > r; H_nu
                  implies E_nu < K - r; firing implies P_nu > N q^r and
                  E(x) := x Delta - N <= N q^r, hence P_nu > E(x).
  4 soundness     at small cells (A <= AMAX) with the route-W cycle list and
                  at every cell with route O: a firing certificate never
                  lands on a cycle element. Route W must find x = 1 at every
                  cell (m, 2m) (positive control of the enumerator).
  5 witness       cell (3,6), x = 1, nu = 2: alpha_2 = 14/9 > 1, H_2 fails,
                  P_2 = 18 < 19 = N q^0, and x = 1 IS a cycle minimum: the
                  H_nu hypothesis is load-bearing.

--mutate MODE plants one defect; every mode must make the run exit 1:
  identity   use 2^D in place of beta = 2^D - 1 on the right-hand side
  offbyone   shift every jump position by +1 before summing P_nu
  threshold  drop the 3^E factor from H_nu (the pre-repair corollary shape)
  alpha      drop the alpha_nu > 1 requirement from the certificate
  edge       admit candidates one class step above b_r (wrong upper edge);
             E(x) <= N q^r then fails, showing the band bound is load-bearing
The sub-check "3^(K-r) = (2^D-1) 3^E 2^(K-r) never holds" documents that the
equality case of the log inequality is vacuous for K > r; it cannot fail on
any valid input and is a recorded derivation, not a leg.

Usage: python3 l620b_independent_check.py [--mutate MODE] [--instances]
       [--amax AMAX] [--quick] [--big]
Exit 0 = every leg green. Runtime: default ~10 s; --big adds the cell
(15601, 24727) with F ~ 54960 (~100 s with --quick, longer without).
"""

from __future__ import annotations

import argparse
import itertools
import sys
from fractions import Fraction

Q = Fraction(2, 3)
failures: list[str] = []
MUT = ""


def check(ok: bool, label: str) -> None:
    print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    if not ok:
        failures.append(label)


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def odd_letters(x: int, n: int) -> list[int]:
    """Letters a_1..a_n of the odd map orbit of odd x > 0 (route J)."""
    letters = []
    for _ in range(n):
        y = 3 * x + 1
        a = v2(y)
        letters.append(a)
        x = y >> a
    return letters


def jumps(letters: list[int]) -> list[tuple[int, int]]:
    """(j, delta) for every letter with a_j >= 2, j 1-indexed."""
    return [(j, a - 1) for j, a in enumerate(letters, start=1) if a >= 2]


def G(j: int, K: int) -> Fraction:
    """G(j) = 2^j 3^(K-j) - 2^K as the statement displays it, for every j;
    an integer > 0 for j < K, zero at j = K, a negative rational for j > K."""
    if j <= K:
        return Fraction(2**j * 3 ** (K - j) - 2**K)
    return Fraction(2**j, 3 ** (j - K)) - 2**K


_S_CACHE: dict[tuple[int, int], int] = {}


def S_word(letters: list[int], K: int, x: int = -1) -> int:
    """S(w) = sum_(j=0)^(K-1) 3^(K-1-j) 2^(c_j) for the first K letters, by
    the Horner recurrence S <- 3 S + 2^(c_j) (L369 section 5's P_n shape)."""
    key = (K, x)
    if x >= 0 and key in _S_CACHE:
        return _S_CACHE[key]
    total, c = 0, 0
    for j in range(K):
        total = 3 * total + (1 << c)
        c += letters[j]
    if x >= 0:
        _S_CACHE[key] = total
    return total


def level_sum(letters: list[int], K: int, Dcap: int) -> int:
    """Route L: sum over levels t <= Dcap of 2^(t-1) G(s_t), s_t < K only."""
    total, c = 0, 0
    reached = 0
    for j in range(1, K):
        c += letters[j - 1]
        d = c - j
        while reached < d and reached < Dcap:
            reached += 1
            total += 2 ** (reached - 1) * G(j, K)
    return total


class Cert:
    """L620 part (B) data for candidate x of band r at cell (K, A), depth nu."""

    def __init__(self, K: int, A: int, r: int, x: int, nu: int):
        self.K, self.A, self.r, self.x, self.nu = K, A, r, x, nu
        self.Delta, self.N = 2**A - 3**K, 3**K - 2**K
        # read enough letters to see nu jumps; jumps come at least every
        # v_2(y+1) letters so K + 64*nu letters always suffice here
        letters = odd_letters(x, K + 64 * nu)
        js = jumps(letters)
        while len(js) < nu:
            letters = odd_letters(x, 2 * len(letters))
            js = jumps(letters)
        self.letters = letters
        self.jumps = js[:nu]
        if MUT == "offbyone":
            self.jumps = [(j + 1, d) for j, d in self.jumps]
        self.D = sum(d for _, d in self.jumps)
        self.jnu = self.jumps[-1][0]
        self.E = self.jnu - r
        self.proper = self.jnu <= K - 1
        alpha, beta, P, Dprev = Fraction(0), 0, Fraction(0), 0
        for j, d in self.jumps:
            coef = 2**Dprev * (2**d - 1)
            alpha += coef * Q ** (j - r)
            beta += coef
            P += coef * G(j, K)
            Dprev += d
        self.alpha, self.beta, self.P = alpha, beta, P
        self.Nqr = Fraction(self.N) * Q**r
        M = (2**self.D - 1) * 3**self.E
        if MUT == "threshold":
            M = 2**self.D - 1
        # H_nu: (3/2)^(K-r) >= M  <=>  3^(K-r) >= M 2^(K-r), exact
        self.H = 3 ** (K - r) >= M * 2 ** (K - r)
        self.H_equal = 3 ** (K - r) == M * 2 ** (K - r)
        self.fires = self.H and (self.alpha > 1 or MUT == "alpha")
        self.Ex = x * self.Delta - self.N

    def rhs(self) -> Fraction:
        beta = Fraction(2**self.D) if MUT == "identity" else Fraction(self.beta)
        return 2**self.K * (Fraction(3, 2) ** (self.K - self.r) * (self.alpha - 1)
                            - (beta - Q**self.r))


def band_edges(K: int, A: int, r: int) -> tuple[int, int]:
    N, Delta = 3**K - 2**K, 2**A - 3**K
    F = Fraction(N, Delta)
    hi = (F * (1 + Q**r)).numerator // (F * (1 + Q**r)).denominator
    lo = (F * (1 + Q ** (r + 1))).numerator // (F * (1 + Q ** (r + 1))).denominator
    return lo, hi


def first_order(K: int, A: int, r: int, cap: int) -> list[int]:
    lo, hi = band_edges(K, A, r)
    m = 2 ** (r + 1)
    start = ((lo + 1 + m) // m) * m - 1  # least x > lo with x == -1 mod m
    if start <= lo:
        start += m
    if MUT == "edge":
        hi += m
    xs = list(range(start, hi + 1, m))
    return xs[:cap]


def cycle_elements_by_words(K: int, A: int) -> set[int]:
    """Route W: all positive integers x with x Delta = rho for an admissible
    position set 0 = q_1 < q_2 < .. < q_K <= A-1 (L2). By L2's remark,
    integrality forces parity fidelity, so these are exactly the odd-start
    elements of T-cycles with K odd steps and A halvings."""
    Delta = 2**A - 3**K
    out: set[int] = set()
    for rest in itertools.combinations(range(1, A), K - 1):
        qs = (0,) + rest
        rho = sum(3 ** (K - i) * 2**q for i, q in enumerate(qs, start=1))
        if rho % Delta == 0 and rho > 0:
            out.add(rho // Delta)
    return out


def returns(x: int, K: int, A: int) -> bool:
    """Route O: does the odd orbit of x return to x after exactly K odd
    steps with exactly A halvings?"""
    y, halvings = x, 0
    for _ in range(K):
        z = 3 * y + 1
        a = v2(z)
        halvings += a
        y = z >> a
    return y == x and halvings == A


def small_cells(amax: int) -> list[tuple[int, int]]:
    cells = []
    for A in range(2, amax + 1):
        K = 1
        while 3**K < 2**A:
            cells.append((K, A))
            K += 1
    return cells


# cells with 2^A > 3^K (A/K a convergent of log2 3 from above); asserted below
MEDIUM_CELLS = [(17, 27), (29, 46), (41, 65), (306, 485)]
BIG_K = 15601  # cell (15601, 24727), F ~ 54960, opt-in with --big (~100 s quick)


def run(amax: int, quick: bool, show: bool, big: bool) -> None:
    cells = small_cells(amax) + MEDIUM_CELLS + ([(BIG_K, 24727)] if big else [])
    for K, A in cells:
        assert 2**A > 3**K, (K, A)
    cap = 200 if quick else 3000
    bigcap = 8 if quick else 40
    n_ident = n_level = n_thresh = n_fire = n_notproper = 0
    ident_ok = level_ok = trunc_ok = notproper_ok = True
    thresh_form_ok = no_equal = implies_ok = fire_ok = True
    ex_ok = True
    fire_instances: list[Cert] = []
    all_instances: list[Cert] = []
    for K, A in cells:
        r = 0
        while True:
            lo, hi = band_edges(K, A, r)
            if hi <= 0 or r > K + 2:
                break
            xs = first_order(K, A, r, bigcap if K == BIG_K else cap)
            for x in xs:
                for nu in (1, 2, 3):
                    c = Cert(K, A, r, x, nu)
                    all_instances.append(c)
                    # leg 1: identity
                    ident_ok &= (c.P - c.Nqr) == c.rhs()
                    n_ident += 1
                    # leg 2: level route and truncation
                    if c.proper:
                        ls = level_sum(c.letters, K, c.D)
                        level_ok &= ls == c.P
                        trunc_ok &= c.P <= S_word(c.letters, K, x) - c.N
                        n_level += 1
                    else:
                        notproper_ok &= not c.H
                        n_notproper += 1
                    # leg 3: threshold
                    if K > r:
                        no_equal &= not c.H_equal
                    if c.H:
                        implies_ok &= c.E < K - r
                    ex_ok &= c.Ex <= c.Nqr
                    n_thresh += 1
                    if c.fires:
                        fire_ok &= c.P > c.Nqr and c.P > c.Ex
                        n_fire += 1
                        fire_instances.append(c)
            r += 1
    print("1. identity leg (route J jumps, exact Fraction)")
    check(ident_ok, f"displacement identity exact on {n_ident} (cell, band, x, nu) instances, nu in 1..3")
    print("2. level leg (route L bookkeeping and the truncation)")
    check(level_ok, f"route J P_nu equals route L level sum on {n_level} proper-prefix instances")
    check(trunc_ok, f"P_nu <= S(w_K) - N on the same {n_level} proper-prefix instances")
    check(notproper_ok, f"H_nu fails on every one of {n_notproper} instances with j_nu >= K (not a proper prefix)")
    print("3. threshold leg")
    check(no_equal, "3^(K-r) = (2^D-1) 3^E 2^(K-r) never holds (equality case vacuous for K > r)")
    check(implies_ok, "H_nu implies E_nu < K - r on every instance where H_nu holds")
    check(ex_ok, f"E(x) = x Delta - N <= N q^r on all {n_thresh} band candidates (upper edge used)")
    check(fire_ok and n_fire > 0, f"firing implies P_nu > N q^r and P_nu > E(x) on all {n_fire} firing instances")
    # leg 4: soundness against route W and route O
    print("4. soundness leg (route W word enumeration, route O orbit return)")
    wcells = small_cells(amax)
    control_ok, sound_w_ok, n_w_checked, n_w_fire = True, True, 0, 0
    for K, A in wcells:
        elems = cycle_elements_by_words(K, A)
        if A == 2 * K:
            control_ok &= 1 in elems
        for c in all_instances:
            if (c.K, c.A) == (K, A):
                n_w_checked += 1
                if c.fires:
                    n_w_fire += 1
                    sound_w_ok &= c.x not in elems
    check(control_ok, "route W finds the real cycle element x = 1 at every cell (m, 2m), m <= amax/2")
    check(sound_w_ok, f"no firing certificate lands on a route-W cycle element ({n_w_fire} firing of {n_w_checked} small-cell instances)")
    sound_o_ok = all(not returns(c.x, c.K, c.A) for c in fire_instances)
    check(sound_o_ok, f"no firing candidate returns to itself after K odd steps with A halvings ({len(fire_instances)} instances, route O)")
    # leg 5: the load-bearing witness
    print("5. witness leg: cell (3,6), x = 1, nu = 2")
    c = Cert(3, 6, 0, 1, 2)
    wit = (c.alpha == Fraction(14, 9) and c.P == 18 and c.Nqr == 19 and returns(1, 3, 6)
           and 1 in cycle_elements_by_words(3, 6) and c.proper)
    check(wit, "alpha_2 = 14/9 > 1, P_2 = 18 < N q^0 = 19, j_2 = 2 < K = 3, and x = 1 is a cycle minimum")
    check(not c.fires, "the certificate does not fire on this real cycle minimum (H_2 fails: 27/8 < 27)")
    if show:
        show_instances(all_instances)


def fmt(c: Cert) -> str:
    return (f"cell=({c.K},{c.A}) r={c.r} x={c.x} nu={c.nu} jumps={c.jumps} D={c.D} E={c.E} "
            f"alpha={c.alpha} beta={c.beta} proper={c.proper} H={c.H} fires={c.fires} "
            f"sign(P-Nq^r)={'+' if c.P > c.Nqr else ('0' if c.P == c.Nqr else '-')} "
            f"E(x)<=Nq^r={c.Ex <= c.Nqr}")


def show_instances(inst: list[Cert]) -> None:
    print("\nCommissioned instances")
    def pick(pred, label, n=3):
        got = [c for c in inst if pred(c)][:n]
        print(f"- {label}: {len(got)} shown")
        for c in got:
            print("    " + fmt(c))
    big = lambda c: c.K == BIG_K
    pick(lambda c: big(c) and c.nu == 1 and c.fires, f"nu = 1 firing at cell K={BIG_K}")
    pick(lambda c: big(c) and c.nu == 3 and c.fires, f"nu = 3 firing at cell K={BIG_K}")
    pick(lambda c: big(c) and c.jumps[-1][1] >= 2 and c.fires, "delta_nu >= 2 firing")
    pick(lambda c: c.x == band_edges(c.K, c.A, c.r)[1] and c.fires, "x at the upper band edge b_r, firing", 4)
    pick(lambda c: c.x == band_edges(c.K, c.A, c.r)[1] and not c.fires, "x at the upper band edge b_r, silent", 2)
    pick(lambda c: c.alpha > 1 and not c.H and c.nu <= 3, "alpha > 1 but H fails (certificate silent)", 4)
    pick(lambda c: not c.proper and c.nu <= 3, "depth-nu prefix not a proper prefix (j_nu >= K)")
    pick(lambda c: (c.K, c.A, c.x) == (3, 6, 1), "cell (3,6) x = 1 (a real cycle minimum), nu = 1..3")
    pick(lambda c: big(c) and c.alpha <= 1 and c.nu == 1, "alpha_1 <= 1 (alpha-test survivor)")
    pick(lambda c: c.K == 306 and c.fires and c.r >= 3, "cell (306,485), r >= 3, firing")


def main() -> None:
    global MUT
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutate", default="", choices=["", "identity", "offbyone", "threshold", "alpha", "edge"])
    ap.add_argument("--instances", action="store_true")
    ap.add_argument("--amax", type=int, default=19)
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--big", action="store_true", help="add cell (15601, 24727)")
    ns = ap.parse_args()
    MUT = ns.mutate
    if MUT:
        print(f"MUTATION PLANTED: {MUT} (this run must exit 1)")
    run(ns.amax, ns.quick, ns.instances, ns.big)
    print()
    if failures:
        print(f"RESULT: FAIL ({len(failures)} leg(s)): {failures}")
        sys.exit(1)
    print("RESULT: PASS (all legs green)")


if __name__ == "__main__":
    main()
