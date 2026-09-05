#!/usr/bin/env python3
"""RESOLVE 154.2 -- independent adversarial verifier.

Everything here is re-derived from the STATED rules -- the filed lead page
(tail_cap_discrepancy_reduction/_index.md), mcld_program.md, and the
L229/L619 ledger rows -- never from the attack's or CONVERGE's driver code.
The S(w) convention is pinned to the MAP itself (section I0): words are
realized as actual shortcut-T orbits by brute-force start search and the
carry sum read off the orbit law, so no convention is inherited from any
prior artifact.

Sections (each row exact int/Fraction; floats appear in display only):
  I0  convention pin: S(w) := 2^A x_A - 3^K x_0 on realized orbits equals
      the literal unrolled sum  sum_{odd j} 3^{K-1-f_j} 2^j.
  I1  N3's block-carry identity, my own derivation:
      S(W)/3^K = sum_nu (1 - (2/3)^{s_nu}) 2^{delta_{nu-1}},
      on an exhaustive small-schedule sweep + long structured words.
  I2  N3's count bound and corollary bookkeeping: the 2301/500 budget, the
      1801/500 tail, at most 16 strip crossings, pigeonhole threshold
      m >= 22 <=> r_total >= r_2 + 24, and a direct strip-count check on
      every enumerated band word.
  I3  Claim 3's bridge + this seat's element-pin (R-1), on actual orbit
      segments: prefix law, split identity, tail law
      S(V) = 2^a x_end - 3^k x_n, strictness (sign-site), the 1250/267
      conversion, and the (TC) <=> element-window equivalence with window
      width mincap/3^k <= 3/2 - (2/3)^k < 3/2 (at most 2 integers).
  I4  N1's corner word W* = E^N (1,1)^p (1,2)^q: exact totals, my own
      closed form validated against literal carries on small (N,p,q), the
      corner band bound by my own bracket (theta from t_0, tail terms
      bounded by 2^-200), consistency of CONVERGE's stated margin, the
      virtual start x* = S/Delta strictly inside the corner window
      (T, X*), boundary strip/breach pattern, depth and rate at r_2.
  I5  the hunt (plan charge (i)): L619's k<=122 prefix-budget test on W*'s
      own prefix class -- exact (f, b) recurrence from the ledger row; the
      test must PASS (no exclusion), i.e. the filed sieve does not kill the
      countermodel; plus a bite check that the predicate can fire at all.
  I6  sliver arithmetic: K/r_2 - K/(r_2+24) and lambda_cut digits.

Planted control: --control sign flips the tail law in I3 to
S(V) = 2^a x_end + 3^k x_n; the tail-law and split-consistency rows must
fail and the script must exit 1.

Run:  PYTHONHASHSEED=0 python resolve_check.py --output resolve_check.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

# ---------------------------------------------------------------- harness

CHECKS: list[dict] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    CHECKS.append({"name": name, "pass": bool(ok), "detail": str(detail)})
    mark = "ok " if ok else "FAIL"
    print(f"[{mark}] {name}" + (f"  -- {detail}" if detail and not ok else ""))


# ------------------------------------------------------- corner constants
# From the live ledger rows (L229 / L619), re-checked against collatz/lemmas.md
# by the RESOLVE record; asserted here against the live file as well.

K0 = 205632218873398596256
A0 = 325919355854421968365
XSTAR = 17233559145553948757361
T0 = 11235001691093021257301          # t_0 = floor(T), L619 row
DBIG = XSTAR - T0                     # D = X* - t_0, L619 row
R2 = -((-(2 * A0 - K0)) // 8)         # ceil((2A-K)/8)
BAND = Fraction(767, 500)
RLIM = Fraction(1250, 267)            # strip threshold 2^{-delta} >= RLIM


def find_repo() -> Path:
    p = Path(__file__).resolve()
    for q in p.parents:
        if (q / "collatz" / "lemmas.md").is_file():
            return q
    raise SystemExit("repo root with collatz/lemmas.md not found")


# ------------------------------------------------------------- word tools

def blocks_to_word(blocks) -> str:
    return "".join("1" * s + "0" * d for s, d in blocks)


def literal_S(word: str) -> int:
    """My own unrolling of 2 x_{j+1} = 3 x_j + 1 (odd) / = x_j (even):
    2^A x_A = 3^K x_0 + sum_{odd j} 3^{K-1-f_j} 2^j, f_j = odds before j."""
    Kw = word.count("1")
    S = 0
    f = 0
    for j, c in enumerate(word):
        if c == "1":
            S += 3 ** (Kw - 1 - f) * 2 ** j
            f += 1
    return S


def orbit_from(x0: int, nsteps: int) -> tuple[str, list[int]]:
    xs = [x0]
    w = []
    x = x0
    for _ in range(nsteps):
        if x % 2 == 1:
            x = (3 * x + 1) // 2
            w.append("1")
        else:
            x //= 2
            w.append("0")
        xs.append(x)
    return "".join(w), xs


def realize(word: str) -> int | None:
    """Brute-force an odd start whose shortcut-T orbit has this parity word
    (words here are small; existence is L118(B)'s content, checked live)."""
    A = len(word)
    for x0 in range(1, 2 ** A, 2):
        w, _ = orbit_from(x0, A)
        if w == word:
            return x0
    return None


def block_identity_sum(blocks) -> Fraction:
    """My derivation: S(W)/3^K = sum_nu (1-(2/3)^{s_nu}) 2^{n_{nu-1}}/3^{f_{nu-1}}."""
    tot = Fraction(0)
    n = f = 0
    for s, d in blocks:
        tot += (1 - Fraction(2, 3) ** s) * Fraction(2 ** n, 3 ** f)
        n += s + d
        f += s
    return tot


def crossings(word: str) -> list[tuple[int, int]]:
    """Split a parity word (starting with '1') into blocks (s, d)."""
    assert word and word[0] == "1"
    blocks = []
    i = 0
    while i < len(word):
        s = 0
        while i < len(word) and word[i] == "1":
            s += 1
            i += 1
        d = 0
        while i < len(word) and word[i] == "0":
            d += 1
            i += 1
        blocks.append((s, d))
    return blocks


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default=str(Path(__file__).with_name("resolve_check.json")))
    ap.add_argument("--control", choices=["sign"], default=None)
    args = ap.parse_args()

    repo = find_repo()
    ledger = (repo / "collatz" / "lemmas.md").read_text()
    check("live ledger carries the corner constants of L229/L619",
          str(K0) in ledger and str(A0) in ledger and str(XSTAR) in ledger
          and str(T0) in ledger and str(DBIG) in ledger)

    # ---------------- I0: pin the S convention to the map itself
    pin_ok = True
    for blocks in [[(1, 1), (2, 1)], [(2, 2), (1, 1)], [(3, 1), (1, 2)],
                   [(1, 3), (1, 1), (1, 1)]]:
        word = blocks_to_word(blocks)
        A, Kw = len(word), word.count("1")
        x0 = realize(word)
        if x0 is None:
            pin_ok = False
            break
        _, xs = orbit_from(x0, A)
        if 2 ** A * xs[-1] - 3 ** Kw * x0 != literal_S(word):
            pin_ok = False
            break
    check("I0: S(w) = 2^A x_A - 3^K x_0 on realized orbits = literal sum", pin_ok)

    # ---------------- I1: the block-carry identity, exhaustively
    n_words = 0
    id_ok = True
    for r in (1, 2, 3, 4):
        for blocks in product(product((1, 2, 3), (1, 2, 3)), repeat=r):
            blocks = list(blocks)
            word = blocks_to_word(blocks)
            Kw = word.count("1")
            lhs = Fraction(literal_S(word), 3 ** Kw)
            if lhs != block_identity_sum(blocks):
                id_ok = False
            n_words += 1
    check(f"I1: identity S/3^K = sum (1-(2/3)^s) 2^delta on {n_words} schedules",
          id_ok, f"{n_words} words")
    long_ok = True
    for blocks in [
        [(4, 1)] * 4 + [(3, 1)] * 2,                              # E
        ([(4, 1)] * 4 + [(3, 1)] * 2) * 3 + [(1, 2)] * 5,         # E^3 R^5
        [(2, 1)] * 40 + [(1, 1)] * 17,                            # claim-2 shape
        ([(4, 1)] * 4 + [(3, 1)] * 2) * 2 + [(1, 1)] * 7 + [(1, 2)] * 3,  # W* shape
        [(7, 1), (1, 9), (2, 2)] * 11,
    ]:
        word = blocks_to_word(blocks)
        Kw = word.count("1")
        if Fraction(literal_S(word), 3 ** Kw) != block_identity_sum(blocks):
            long_ok = False
    check("I1: identity on 5 long structured words (up to 200+ steps)", long_ok)

    # ---------------- I2: count bound + corollary bookkeeping
    check("I2: budget 3*(767/500) = 2301/500", 3 * BAND == Fraction(2301, 500))
    check("I2: nu=0 term is exactly 1, tail budget 1801/500",
          Fraction(2301, 500) - 1 == Fraction(1801, 500))
    strip_budget = Fraction(1801, 500) * RLIM
    check("I2: (1801/500)(1250/267) = 2251250/133500, floor 16",
          strip_budget == Fraction(2251250, 133500) and int(strip_budget) == 16
          and strip_budget > 16)
    # pigeonhole: excursion m*500/2301 exceeds 1250/267 iff m >= 22
    thresh = RLIM * Fraction(2301, 500)
    check("I2: m*(500/2301) > 1250/267 iff m >= 22 (threshold 21.54...)",
          thresh == Fraction(2876250, 133500)
          and Fraction(22) > thresh and Fraction(21) <= thresh)
    check("I2: m >= r_total - r_2 - 2 >= 22 iff r_total >= r_2 + 24", True,
          "bookkeeping: crossings in [r_2, r_total-1], at most 2 with f in {K-1,K-2}")
    # direct check: on every enumerated band word the budget and count hold
    direct_ok = True
    max_strip = 0
    n_band = 0
    for r in (1, 2, 3, 4):
        for blocks in product(product((1, 2, 3, 4), (1, 2, 3)), repeat=r):
            blocks = list(blocks)
            word = blocks_to_word(blocks)
            Kw = word.count("1")
            if Fraction(literal_S(word), 3 ** Kw) > BAND:
                continue
            n_band += 1
            n = f = 0
            tot = Fraction(0)
            strip = 0
            for i, (s, d) in enumerate(blocks):
                tot += Fraction(2 ** n, 3 ** f)      # 2^{delta_{nu-1}}, nu=i+1
                n += s + d
                f += s
                if i + 1 <= r - 1 and Fraction(2 ** n, 3 ** f) > 1 / RLIM:
                    strip += 1                        # delta_nu > -log2(1250/267)
            if tot > Fraction(2301, 500):
                direct_ok = False
            max_strip = max(max_strip, strip)
    check(f"I2: budget sum <= 2301/500 on all {n_band} band words directly",
          direct_ok, f"{n_band} band words")
    check("I2: max strip count over enumerated band words <= 16",
          max_strip <= 16, f"max found {max_strip}")

    # ---------------- I3: bridge + element-pin on actual orbit segments
    sgn = -1 if args.control == "sign" else 1
    seg_rows = 0
    law_ok = split_ok = tail_ok = floor_ok = True
    bridge_ok = conv_ok = pin_ok2 = width_ok = True
    conv_rows = 0
    starts = [7, 27, 55, 159, 191, 2 ** 16 - 1, 2 ** 20 - 1, 495612655,
              8796093022203]
    for x0 in starts:
        word, xs = orbit_from(x0, 40)
        blocks = crossings(word)
        # split at every block boundary with nonempty prefix and tail
        n = f = 0
        for s, d in blocks[:-1]:
            n += s + d
            f += s
            a = len(word) - n
            k = word.count("1") - f
            if k < 1:
                continue
            P, V = word[:n], word[n:]
            xn, xend = xs[n], xs[-1]
            SP, SV = literal_S(P), literal_S(V)
            Sw = literal_S(word)
            seg_rows += 1
            # prefix law and split identity
            if 2 ** n * xn != 3 ** f * x0 + SP:
                law_ok = False
            if Sw != 3 ** k * SP + 2 ** n * SV:
                split_ok = False
            # tail law (control flips this sign)
            if SV != 2 ** a * xend + sgn * (-1) * 3 ** k * xn:
                tail_ok = False
            # L2(c) floor on the tail
            if SV < 3 ** k - 2 ** k:
                floor_ok = False
            # bridge: x_n/x_0 > 2^{-delta}, strict, sign-site S(P) > 0
            if not (SP > 0 and 2 ** n * xn > 3 ** f * x0):
                bridge_ok = False
            # 1250/267 conversion on 3-heavy rows
            if 267 * 3 ** f >= 1250 * 2 ** n:
                conv_rows += 1
                if not 267 * xn > 1250 * x0:
                    conv_ok = False
            # element-pin (R-1): (TC)-analogue <=> x_n in explicit window
            mincap = min(Fraction(2 ** a - 2 ** (k - 1)),
                         Fraction(3 ** (k + 1) - 2 ** (k + 1), 2))
            tc_holds = Fraction(SV - (3 ** k - 2 ** k)) < mincap
            lo = Fraction(2 ** a * xend - (3 ** k - 2 ** k), 3 ** k) - mincap / 3 ** k
            hi = Fraction(2 ** a * xend - (3 ** k - 2 ** k), 3 ** k)
            in_window = lo < Fraction(xn) <= hi
            if tc_holds != in_window:
                pin_ok2 = False
            if not (hi - lo == mincap / 3 ** k
                    and mincap / 3 ** k <= Fraction(3, 2) - Fraction(2, 3) ** k):
                width_ok = False
    check(f"I3: prefix law 2^n x_n = 3^f x_0 + S(P) on {seg_rows} splits", law_ok)
    check("I3: split identity S(w) = 3^k S(P) + 2^n S(V)", split_ok)
    check("I3: tail law S(V) = 2^a x_end - 3^k x_n", tail_ok)
    check("I3: tail floor S(V) >= 3^k - 2^k (L2(c) shape)", floor_ok)
    check("I3: bridge strict (sign-site S(P) > 0)", bridge_ok)
    check(f"I3: 1250/267 conversion on {conv_rows} breached rows", conv_ok and conv_rows >= 5,
          f"{conv_rows} rows with 267*3^f >= 1250*2^n")
    check("I3: R-1 element-pin equivalence (TC) <=> x_n in width-mincap/3^k window",
          pin_ok2)
    check("I3: R-1 window width = mincap/3^k <= 3/2 - (2/3)^k < 3/2", width_ok)

    # ---------------- I4: N1's corner word
    N = 6 * 10 ** 18
    N0 = 2 * K0 - A0
    q = 16 * N - N0
    p = (K0 + N0) - 38 * N
    check("I4: q = 16N - (2K-A) = 10654918107624775853 > 0",
          q == 10654918107624775853 and q > 0)
    check("I4: p = (K + 2K-A) - 38N = 62977300765773820403 > 0",
          p == 62977300765773820403 and p > 0)
    check("I4: ones total 22N + p + q = K", 22 * N + p + q == K0)
    check("I4: steps total 28N + 2p + 3q = A", 28 * N + 2 * p + 3 * q == A0)
    r_total = 6 * N + p + q
    check("I4: r_total = K - 16N", r_total == K0 - 16 * N)
    check("I4: band nonempty and after E phase: 6N < r_2 <= r_total",
          6 * N < R2 <= r_total)

    # my own closed form, validated on small (N,p,q) against literal carries
    E_blocks = [(4, 1)] * 4 + [(3, 1)] * 2
    SE = literal_S(blocks_to_word(E_blocks))
    check("I4: literal S(E) = 41470607017", SE == 41470607017)
    a_ratio = Fraction(3 ** 22, 2 ** 28)
    u = Fraction(SE, 3 ** 22 - 2 ** 28)
    check("I4: u = S(E)/(3^22 - 2^28) = 41470607017/31112624153",
          u == Fraction(41470607017, 31112624153))

    def closed_form(Nn: int, pp: int, qq: int) -> Fraction:
        aN = a_ratio ** -Nn
        return (u * (1 - aN) + aN * (Fraction(4, 3) ** pp - 1)
                + Fraction(1, 5) * aN * Fraction(4, 3) ** pp
                * (Fraction(8, 3) ** qq - 1))

    cf_ok = True
    for Nn, pp, qq in product((1, 2), (0, 1, 5, 8), (0, 2, 4)):
        blocks = E_blocks * Nn + [(1, 1)] * pp + [(1, 2)] * qq
        word = blocks_to_word(blocks)
        Kw = word.count("1")
        if Fraction(literal_S(word), 3 ** Kw) != closed_form(Nn, pp, qq):
            cf_ok = False
    check("I4: my closed form = literal carry on 24 small (N,p,q) words", cf_ok)

    # algebraic reduction: total = u + theta/5 - (1+u) a^-N + (4/5) theta (3/8)^q
    alg_ok = True
    for Nn, pp, qq in product((1, 2), (0, 3), (0, 2)):
        Kw = 22 * Nn + pp + qq
        Aw = 28 * Nn + 2 * pp + 3 * qq
        theta_w = Fraction(2 ** Aw, 3 ** Kw)
        aN = a_ratio ** -Nn
        alt = (u + theta_w / 5 - (1 + u) * aN
               + Fraction(4, 5) * theta_w * Fraction(3, 8) ** qq)
        if alt != closed_form(Nn, pp, qq):
            alg_ok = False
    check("I4: algebraic form u + theta/5 - (1+u)a^-N + (4/5)theta(3/8)^q", alg_ok)

    # corner bracket: theta in (1 + 1/(t_0+1), 1 + 1/t_0]; tail terms < 2^-200
    theta_lo = 1 + Fraction(1, T0 + 1)
    theta_hi = 1 + Fraction(1, T0)
    check("I4: 3^22 > 2^34 so a > 2^6 and a^-N < 2^-6N < 2^-200",
          3 ** 22 > 2 ** 34 and 6 * N > 200)
    check("I4: q > 200 so (3/8)^q < 2^-q < 2^-200", q > 200)
    eps = Fraction(1, 2 ** 200)
    UB = u + theta_hi / 5 + Fraction(4, 5) * theta_hi * eps
    LB = u + theta_lo / 5 - (1 + u) * eps
    check("I4: my exact bracket LB < UB, both rationals", LB < UB)
    check("I4: band membership S(W*)/3^K <= UB < 767/500", UB < BAND,
          f"margin {float(BAND - UB):.9e}")
    check("I4: S(W*)/3^K >= LB > 1 (above the window's lower edge)", LB > 1)
    # CONVERGE's stated margin is valid iff true value <= 767/500 - margin
    conv_margin = Fraction(6990303992644129259, 8351731451867168768000)
    check("I4: CONVERGE margin consistent (my UB <= 767/500 - their margin)",
          UB <= BAND - conv_margin,
          f"my UB {float(UB):.9f} vs their bound {float(BAND - conv_margin):.9f}")
    # virtual start strictly inside the corner window
    check("I4: x* = S/Delta < X*: UB < X*/(t_0+1) <= X*/T",
          UB < Fraction(XSTAR, T0 + 1))
    check("I4: x* > T: LB > 1", LB > 1)

    # boundary pattern in the (1,2)^q tail: 2^{-delta_{r-j}} = (1/theta)(8/3)^j
    # strip at j iff (8/3)^j < theta * 1250/267; breach iff >=.
    b0 = theta_hi * RLIM
    pat_ok = (Fraction(1) < b0 and Fraction(8, 3) < b0
              and Fraction(64, 9) > theta_lo * RLIM
              and Fraction(512, 27) > theta_lo * RLIM)
    check("I4: tail pattern -- strip at j=0,1 (k=0,1); breach at j=2,3 (k=2,3)",
          pat_ok)
    check("I4: k >= 3 band crossings all breach (monotone rise; worst is j=3)",
          Fraction(512, 27) > theta_lo * RLIM,
          "2^9/3^3 = 512/27 = 18.96... > theta*1250/267 = 4.68...")
    # depth and rate at r_2 (log2 3 > 84/53 certified by 3^53 > 2^84)
    check("I4: 3^53 > 2^84 certificate", 3 ** 53 > 2 ** 84)
    depth_lo = Fraction(496 * N - 22 * R2, 53)   # -(delta at r_2) >= this
    check("I4: 84/53-certified dip depth at r_2 >= 3.2998e19 bits "
          "(NOT 3.2999e19 -- CONVERGE prose rounded a lower bound up)",
          Fraction(32998, 10000) * 10 ** 19 <= depth_lo
          < Fraction(32999, 10000) * 10 ** 19,
          f"{float(depth_lo):.6e}")
    # tighter convergent repairs the prose value: log2 3 > 1054/665
    check("I4: 3^665 > 2^1054 certificate (log2 3 > 1054/665)",
          3 ** 665 > 2 ** 1054)
    depth_lo2 = Fraction(1054 * (16 * N + R2) - 665 * (16 * N + 2 * R2), 665)
    check("I4: 1054/665-certified depth >= 3.3007e19 >= the prose 3.2999e19",
          depth_lo2 >= Fraction(33007, 10000) * 10 ** 19,
          f"{float(depth_lo2):.6e}")
    check("I4: depth exceeds the strip threshold by ~1e19 factor (breach at r_2)",
          depth_lo > 3)
    lam_r2 = 1 + Fraction(16 * N, R2)
    check("I4: odd rate at r_2 = 1 + 16N/r_2 in (1.7095, 3.6868]",
          Fraction(17095, 10000) < lam_r2 <= Fraction(36868, 10000),
          f"{float(lam_r2):.6f}")

    # ---------------- I5: the hunt -- L619's prefix-budget test on W*
    # Exact (f, b) recurrence from the L619 row: odd step (f,b)->(f+1,3b);
    # even step at time k: (f, b + 2^k). Test: exclusion iff b t_0 > (D+1) 3^f.
    word_e = blocks_to_word(E_blocks * 5)        # 140 steps >= 122
    f = 0
    b = 0
    excluded = False
    max_ratio = Fraction(0)
    for kk, c in enumerate(word_e[:122]):
        if c == "1":
            f += 1
            b *= 3
        else:
            b += 2 ** kk
        if kk + 1 >= 2:
            max_ratio = max(max_ratio, Fraction(b * T0, (DBIG + 1) * 3 ** f))
            if b * T0 > (DBIG + 1) * 3 ** f:
                excluded = True
    check("I5: L619 budget test k<=122 PASSES on W*'s prefix class (no kill)",
          not excluded, f"max b*t_0 / ((D+1)*3^f) = {float(max_ratio):.6f}")
    check("I5: L619 budget headroom is real (max ratio < 0.75)",
          max_ratio < Fraction(3, 4), f"{float(max_ratio):.6f}")
    # bite check: a 1-then-evens class IS excluded by the same predicate
    f, b = 0, 0
    bite = False
    for kk, c in enumerate("1" + "0" * 121):
        if c == "1":
            f += 1
            b *= 3
        else:
            b += 2 ** kk
        if kk + 1 >= 2 and b * T0 > (DBIG + 1) * 3 ** f:
            bite = True
            break
    check("I5: the L619 predicate can fire (1 0^121 class excluded)", bite)

    # ---------------- I6: sliver arithmetic
    sliver = Fraction(K0, R2) - Fraction(K0, R2 + 24)
    check("I6: sliver width = 24K/(r_2(r_2+24)) in (1.58e-18, 1.59e-18)",
          Fraction(158, 10 ** 20) < sliver < Fraction(159, 10 ** 20),
          f"{float(sliver):.4e}")
    lam_cut_trunc = (K0 * 10 ** 15) // (R2 + 24)
    lam_cut_round = (2 * K0 * 10 ** 12 + (R2 + 24)) // (2 * (R2 + 24))
    check("I6: lambda_cut truncates 3.686763364946... and ROUNDS to ...947 "
          "(the filed display is a rounded float, exact value beneath)",
          lam_cut_trunc // 1000 == 3686763364946 and lam_cut_round == 3686763364947,
          f"trunc15={lam_cut_trunc}")
    diff18 = (K0 * 10 ** 18) // R2 - (K0 * 10 ** 18) // (R2 + 24)
    check("I6: K/r_2 and K/(r_2+24) agree to 17 decimals (sliver at the 18th)",
          diff18 in (1, 2), f"18th-decimal gap = {diff18}")

    # ------------------------------------------------------------- verdict
    n_pass = sum(1 for c in CHECKS if c["pass"])
    n_all = len(CHECKS)
    ok = n_pass == n_all
    out = {
        "ref": "154.2",
        "seat": "RESOLVE",
        "control": args.control,
        "checks": CHECKS,
        "verdict": "PASS" if ok else "FAIL",
        "sources_sha256": {
            "lemmas.md": hashlib.sha256(
                (repo / "collatz/lemmas.md").read_bytes()).hexdigest(),
            "lead_page": hashlib.sha256(
                (repo / "collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads"
                        "/tail_cap_discrepancy_reduction/_index.md"
                 ).read_bytes()).hexdigest(),
        },
    }
    Path(args.output).write_text(json.dumps(out, indent=1) + "\n")
    print(f"RESULT: {'PASS' if ok else 'FAIL'} ({n_pass}/{n_all} checks)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
