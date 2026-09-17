#!/usr/bin/env python3
"""RESOLVE 126.3 leg: (T15-REACH) -- the archimedean barrier reaches every
supercritical density (see the route's (T15-REACH) for the prose).

Statement checked here.  In u = y - 5 the gap-one low-lift blocks compose to
A(u) = (9/8)u (block 110) and B(u) = (3/4)u - 3/2 (block 10).  For a rational
threshold t >= 2, G_t applies A when u < t, else B.  Then, for every start in
[0, (9/8)t]:

  (i)   [0, (9/8)t] is G_t-invariant (exact endpoints; fails for t < 2), the
        state before every B lies in [t, (9/8)t], and every B-image is < t;
  (ii)  the cycle-telescoping displays hold at EVERY B-index I, as exact
        rational inequalities (K_I = A-blocks before the I-th B, m_1 = A-blocks
        before the first B):
          LOWER:  (9/8)^(K_I+1)       >= [(4/3) * 9t/(9t-16)]^(I-1)
          UPPER:  (9/8)^(K_I-m_1-1)   <= [(4/3) * t/(t-2)]^(I-1)     (t > 2)
        -- these force p_lo(t) <= liminf p <= limsup p <= p_hi(t) with
        p_lo(t) > p* strictly and both envelopes -> p* as t -> infinity;
  (iii) the letter-level telescoping y_0 = -Phi_R(u^(N)) + (2^N/3^{H_N}) y_N
        holds exactly at every block boundary and the residual shrinks, so
        Phi_R(v(y_0)) = -y_0 exactly;
  (iv)  v_2 descends by exactly 1 per letter once negative; the dyadic family
        enters at letter 0 and the even-over-odd family at letter 1, so both
        families are aperiodic (expanding-period fixed points have odd
        denominator -- composition arithmetic checked on sample periods).

Hence aperiodic supercritical gap-one low-lift words realize Phi_R values of
both arithmetic types at densities arbitrarily close to p* from above: the
(T15-BAR) barrier bites at the threshold, not only at p >= 21/22.

Every comparison is exact integer/Fraction arithmetic; no floats decide.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

THRESHOLDS = [F(2), F(3), F(9, 2), F(7), F(25), F(1000), F(10**6)]


class MutationFired(Exception):
    """Raised when a red mutation correctly breaks the checked statement."""


def v2(x: F) -> int | None:
    if x == 0:
        return None
    num, den, k = abs(x.numerator), x.denominator, 0
    while num % 2 == 0:
        num //= 2
        k += 1
    while den % 2 == 0:
        den //= 2
        k -= 1
    return k


def g1(y: F) -> F:
    return (3 * y - 1) / 2


def g0(y: F) -> F:
    return y / 2


def block_A(u: F) -> F:
    return F(9, 8) * u


def block_B(u: F, mutation: str) -> F:
    if mutation == "no_deposit":
        return F(3, 4) * u
    return F(3, 4) * u - F(3, 2)


def check(ok: bool, msg: str) -> None:
    if not ok:
        raise MutationFired(msg)


# ------------------------------------------------------------ static layer
def static_invariance(t: F) -> None:
    check(block_B(t, "none") >= 0, f"B(t) < 0 at t={t}: interval not invariant")
    check(block_B(F(9, 8) * t, "none") <= F(9, 8) * t,
          f"B(9t/8) escapes at t={t}")
    check(block_B(F(9, 8) * t, "none") < t, f"B-image >= t at t={t}")
    check(block_A(t) == F(9, 8) * t, f"A endpoint wrong at t={t}")


def block_identities(shape: str) -> None:
    for y in [F(n, d) for n in (-11, -4, 3, 9, 16) for d in (1, 2, 7)]:
        if shape == "110":
            comp = g0(g1(g1(y)))
        else:                                   # mutated shape "101"
            comp = g1(g0(g1(y)))
        check(comp == block_A(y - 5) + 5,
              f"block composition {shape} != (9y-5)/8 at y={y}")


# ------------------------------------------------------------- orbit layer
def run_orbit(t: F, u0: F, nblocks: int, mutation: str) -> dict:
    u, K, word_len = F(u0), 0, 0
    ledger: list[tuple[int, int]] = []          # (I, K_I) at each B
    m1 = None
    for _ in range(nblocks):
        check(0 <= u <= F(9, 8) * t,
              f"orbit left [0, 9t/8] at t={t} from u0={u0}")
        take_A = (u < t) if mutation != "swap_branches" else (u >= t)
        if take_A:
            u = block_A(u)
            K += 1
        else:
            if mutation not in ("swap_branches",):
                check(t <= u <= F(9, 8) * t,
                      f"B fired outside its domain at t={t}")
            if m1 is None:
                m1 = K
            ledger.append((len(ledger) + 1, K))
            u = block_B(u, mutation)
        word_len += 1
    return {"ledger": ledger, "m1": 0 if m1 is None else m1, "K": K,
            "blocks": word_len}


def cycle_displays(t: F, res: dict) -> tuple[int, int]:
    lo_base = F(4, 3) * F(9 * t, 9 * t - 16)
    hi_base = None if t <= 2 else F(4, 3) * F(t, t - 2)
    m1, n_lo, n_hi = res["m1"], 0, 0
    for (I, K_I) in res["ledger"]:
        if I < 2:
            continue
        check(F(9, 8) ** (K_I + 1) >= lo_base ** (I - 1),
              f"LOWER display fails at t={t}, B-index I={I}")
        n_lo += 1
        if hi_base is not None and K_I - m1 - 1 >= 0:
            check(F(9, 8) ** (K_I - m1 - 1) <= hi_base ** (I - 1),
                  f"UPPER display fails at t={t}, B-index I={I}")
            n_hi += 1
    return n_lo, n_hi


def letter_checks(t: F, y0: F, nletters: int, expect_entry: int) -> None:
    y, H, N, acc = F(y0), 0, 0, F(0)
    prev, entry = v2(F(y0)), None
    if prev is not None and prev < 0:
        entry = 0
    while N < nletters:
        blk = "110" if (y - 5) < t else "10"
        for ch in blk:
            if ch == "1":
                H += 1
                acc += F(2**N, 3**H)
                y = g1(y)
            else:
                y = g0(y)
            N += 1
            cur = v2(y)
            if prev is not None and prev < 0:
                check(cur == prev - 1,
                      f"v2 descent broken at t={t}, y0={y0}, letter {N}")
            if cur is not None and cur < 0 and entry is None:
                entry = N
            prev = cur
        check(acc + F(2**N, 3**H) * y == F(y0),
              f"telescoping identity fails at t={t}, y0={y0}, N={N}")
    check(entry == expect_entry,
          f"v2 entry at letter {entry}, expected {expect_entry} "
          f"(t={t}, y0={y0})")
    check(F(2**N, 3**H) * y < y0,
          f"residual failed to shrink below y0 at t={t}, y0={y0}")


# ----------------------------------------------------- period arithmetic
def period_fixed_points() -> None:
    for wb in [("A",) * 21 + ("B",), ("A", "B"),
               ("A", "A", "B", "A", "B"), ("A",) * 5 + ("B", "A", "A", "B")]:
        s, c = F(1), F(0)
        for b in wb:
            if b == "A":
                s, c = F(9, 8) * s, F(9, 8) * c - F(5, 8)
            else:
                s, c = F(3, 4) * s, F(3, 4) * c - F(1, 4)
        L = sum(3 if b == "A" else 2 for b in wb)
        H = sum(2 if b == "A" else 1 for b in wb)
        check(s == F(3**H, 2**L), f"period slope != 3^H/2^L for {wb}")
        if s != 1:
            fix = c / (1 - s)
            check(fix.denominator % 2 == 1 and (3**H - 2**L) % 2 == 1,
                  f"period fixed point has even denominator for {wb}")


# -------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, required=True,
                    help="JSON output path (scratch only)")
    ap.add_argument("--blocks", type=int, default=2200)
    ap.add_argument("--mutation", default="none",
                    choices=["none", "no_deposit", "bad_threshold",
                             "wrong_block_shape", "swap_branches"])
    args = ap.parse_args()
    payload: dict = {"mutation": args.mutation, "thresholds":
                     [str(t) for t in THRESHOLDS]}
    try:
        if args.mutation == "bad_threshold":
            static_invariance(F(3, 2))
        for t in THRESHOLDS:
            static_invariance(t)
        block_identities("101" if args.mutation == "wrong_block_shape"
                         else "110")
        n_lo = n_hi = n_orb = 0
        mut = args.mutation if args.mutation in ("no_deposit",
                                                 "swap_branches") else "none"
        sweep = ([F(25)] if mut == "no_deposit"
                 else [F(7)] if mut == "swap_branches" else THRESHOLDS)
        for t in sweep:
            for u0 in (F(1), F(1, 3), t / 4 + F(3, 8), F(9, 8) * t):
                res = run_orbit(t, u0, args.blocks, mut)
                lo, hi = cycle_displays(t, res)
                n_lo, n_hi, n_orb = n_lo + lo, n_hi + hi, n_orb + 1
        if args.mutation == "none":
            for t in THRESHOLDS:
                letter_checks(t, F(6), 1200, expect_entry=1)
                letter_checks(t, (2 * t + 43) / 8, 1200, expect_entry=0)
            period_fixed_points()
        payload |= {"result": "PASS", "orbits": n_orb,
                    "lower_checks": n_lo, "upper_checks": n_hi}
        args.output.write_text(json.dumps(payload, indent=1, sort_keys=True))
        print(f"LOPEZ STOLL REACH PASS: thresholds={len(THRESHOLDS)} "
              f"orbits={n_orb} lower={n_lo} upper={n_hi} "
              f"blocks={args.blocks}")
        return 0
    except MutationFired as exc:
        payload |= {"result": "MUTATION_FIRED", "failure": str(exc)}
        args.output.write_text(json.dumps(payload, indent=1, sort_keys=True))
        print(f"LOPEZ STOLL REACH MUTATION FIRED: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
