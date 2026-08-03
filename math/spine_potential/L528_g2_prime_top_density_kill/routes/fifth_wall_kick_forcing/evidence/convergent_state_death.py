#!/usr/bin/env python3
"""CONVERGE 167.1 — independent verification of the ATTACK claims, plus the
sharpened convergent-state death (CSD).

This is a CONVERGE artifact.  It deliberately does NOT import or reuse any
attack driver.  It closes three gaps in the attack's own machine support and
tests the CSD strengthening:

  G1  the eigen-condition rows (5,4,-1) and (19,8,-11) are HARD-CODED in
      ``echo_regular_class_death.py``; they are derived here from the (7)
      transition law, and the uniqueness of (1,-1,1) is re-proved by hand.
  G2  the attack never exhibits a real integer seed's germ; here the longest
      in-alphabet germ found by search is verified end to end (master ledger,
      cancellation, ranges, true depth reading, I4, kick stream, (P5.9)).  The
      search also finds germs whose PINNED segment (2^{N_j} > n, where every
      further lift is forced to zero) is nonempty: 31 in range, the best with
      two pinned edges.  Those give a REALIZED kick-free tail on which the
      tail claims are checked; the 120-edge tail is the forced recursion, and
      is counterfactual by construction.
  G3  the tail claims are checked on the forced zero-kick recursion (the exact
      object RNEP quantifies over): total variation as an EQUALITY, state
      convergence, and the CSD claims -- continuity alone forces convergence,
      and a continuous reader's nonsummable toll must OSCILLATE.

Exact arithmetic only (int / Fraction).  Exit 0 iff every check passes.
"""

from __future__ import annotations

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

CHECKS = 0
FAILURES: list[str] = []


def check(cond: bool, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    out = 0
    while n % 2 == 0:
        out += 1
        n //= 2
    return out


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


# ---------------------------------------------------------------- G1: rows

def eigen_rows() -> dict[str, object]:
    """Derive the two g-coefficient conditions from the zero-lift law (7).

    (7):  f' = f/a + (1/a - 1/(2p)) g,   b' = b/a + g/(2p),   g' = g/p,
    with a = 2^(d+1), p = 3^d.  A form L = A f + C b + E g satisfies
    L' = L/a iff its g-coefficient condition holds (the f and b coefficients
    match identically).  Rows are returned in primitive integer form.
    """
    rows: dict[int, tuple[int, int, int]] = {}
    for d in (2, 3):
        a = Fraction(2 ** (d + 1))
        p = Fraction(3**d)
        coeffs = [
            1 / a - 1 / (2 * p),   # g-coefficient contributed by f'
            1 / (2 * p),           # ... by b'
            1 / p - 1 / a,         # ... by g' minus the target E/a
        ]
        den = 1
        for c in coeffs:
            den = den * c.denominator // math.gcd(den, c.denominator)
        ints = [int(c * den) for c in coeffs]
        g = 0
        for i in ints:
            g = math.gcd(g, abs(i))
        prim = tuple(i // g for i in ints)
        if prim[0] < 0:
            prim = tuple(-i for i in prim)
        rows[d] = prim  # type: ignore[assignment]
    check(rows[2] == (5, 4, -1), f"derived row d=2 is {rows[2]}, expected (5,4,-1)")
    check(rows[3] == (19, 8, -11), f"derived row d=3 is {rows[3]}, expected (19,8,-11)")

    r2, r3 = rows[2], rows[3]
    cross = (
        r2[1] * r3[2] - r2[2] * r3[1],
        r2[2] * r3[0] - r2[0] * r3[2],
        r2[0] * r3[1] - r2[1] * r3[0],
    )
    check(cross == (-36, 36, -36), f"cross product {cross}")
    check(all(sum(x * y for x, y in zip(r, (1, -1, 1))) == 0 for r in (r2, r3)),
          "(1,-1,1) is not in the nullspace")
    check(cross != (0, 0, 0), "rows dependent; the uniqueness claim would fail")
    # independent hand solution: 5A+4C=E and 19A+8C=11E give A=E, C=-E.
    for E in (Fraction(1), Fraction(-3), Fraction(7, 5)):
        check(all(E * r[0] - E * r[1] + E * r[2] == 0 for r in (r2, r3)),
              f"hand solution fails at E={E}")
    return {"rows": {str(k): list(v) for k, v in rows.items()}, "cross": list(cross)}


# --------------------------------------- germ machinery (fully independent)

def block_step(z: int, d: int) -> int:
    """z |-> (3^d z + 2^d) / 2^(d+1); exact, asserted integral."""
    num = 3**d * z + 2**d
    assert num % (1 << (d + 1)) == 0
    return num // (1 << (d + 1))


def germ_of(z0: int, max_blocks: int = 400) -> list[int]:
    """The maximal in-alphabet depth word of the integer seed z0 = x0 + 1."""
    word: list[int] = []
    z = z0
    while len(word) < max_blocks:
        d = v2(z)
        if d not in (2, 3):
            break
        word.append(d)
        z = block_step(z, d)
    return word


def clocks(word: list[int]) -> tuple[list[int], list[int]]:
    ns, ds = [0], [0]
    for d in word:
        ns.append(ns[-1] + d + 1)
        ds.append(ds[-1] + d)
    return ns, ds


def germ_search() -> dict[str, object]:
    """Search for (a) the longest germ, (b) any germ with a PINNED tail.

    A pinned edge is an edge j with 2^{N_j} > n: past it every lift is forced
    to zero, so a pinned edge is where a genuine kick-free tail would start.
    The margin  max_j (N_j) - log2(n)  measures how close a germ comes.
    """
    best_len = (0, 0, [])           # (blocks, z0, word)
    best_margin = (-10.0**9, 0, [])  # (margin, z0, word)
    best_pinned = (0, 0, [])         # (pinned edges, z0, word)
    pinned_found = 0
    scanned = 0
    seeds: list[int] = []
    for r in range(1, 13):
        for k in range(1, 600, 2):
            z = (1 << (3 * r + 2)) * k - 4
            if z > 0:
                seeds.append(z)
    seeds.extend(range(4, 400000, 4))
    for z0 in seeds:
        if v2(z0) not in (2, 3):
            continue
        scanned += 1
        word = germ_of(z0)
        if not word:
            continue
        ns, _ = clocks(word)
        n = z0 - 1
        margin = ns[len(word)] - math.log2(n) if n > 1 else 99.0
        if len(word) > best_len[0]:
            best_len = (len(word), z0, word)
        if margin > best_margin[0]:
            best_margin = (margin, z0, word)
        # a pinned EDGE needs N_j > log2(n) for some j < len(word)
        pinned = sum(1 for j in range(len(word)) if (1 << ns[j]) > n)
        if pinned:
            pinned_found += 1
            if pinned > best_pinned[0]:
                best_pinned = (pinned, z0, word)
    return {
        "seeds_scanned": scanned,
        "most_pinned_edges": best_pinned[0],
        "most_pinned_z0": best_pinned[1],
        "most_pinned_word": best_pinned[2],
        "longest_blocks": best_len[0],
        "longest_z0": best_len[1],
        "longest_word": best_len[2],
        "best_pinning_margin_bits": round(best_margin[0], 4),
        "best_margin_z0": best_margin[1],
        "best_margin_word": best_margin[2],
        "germs_with_a_pinned_edge": pinned_found,
    }


def verify_realized_germ(z0: int, word: list[int]) -> dict[str, object]:
    """Every claimed identity, range and recurrence on a real integer germ."""
    n = z0 - 1
    ns, ds = clocks(word)
    carries = [0]
    for j, d in enumerate(word):
        carries.append(3**d * carries[-1] + (1 << (ns[j] + d)))

    qs: list[Fraction] = []
    Ss: list[Fraction] = []
    Ps: list[Fraction] = []
    ms: list[int] = []
    Rs: list[int] = []
    for j in range(len(word) + 1):
        N, D = ns[j], ds[j]
        R = n % (1 << N)
        y = R
        for _ in range(N):
            y = T(y)
        B = carries[j]
        check((1 << N) * (y + 1) == 3**D * (R + 1) + B, f"ledger at j={j}")
        q = Fraction(y, 3**D) - Fraction(B, (1 << N) * 3**D) + Fraction(1, 3**D)
        check(q == Fraction(R + 1, 1 << N), f"q cancellation at j={j}")
        check(Fraction(0) < q <= 1, f"q range at j={j}")
        S = Fraction(B, 3**D)
        check(S < 4, f"S bound at j={j}")
        check((1 << N) * (y + 1) == 3**D * ((R + 1) + S), f"z ledger at j={j}")
        P = S / (R + 1 + S)
        check(Fraction(0) <= P < 1, f"P range at j={j}")
        qs.append(q); Ss.append(S); Ps.append(P); ms.append(R + 1); Rs.append(R)

    # I4 with the TRUE seed m = z0 (not the truncated residue, whose orbit
    # continuation need not agree with n's -- the reason a residue-side depth
    # reading is NOT claimed and must not be checked).
    z_true = z0
    for j, d in enumerate(word):
        N, D = ns[j], ds[j]
        check((1 << N) * z_true == 3**D * z0 + carries[j], f"I4 ledger at j={j}")
        check(v2(z_true) == d, f"true depth reading at j={j}")
        check(v2(3**D * z0 + carries[j]) == N + d, f"I4 window identity at j={j}")
        z_true = block_step(z_true, d)

    taus: list[int] = []
    for j, d in enumerate(word):
        num = Rs[j + 1] - Rs[j]
        check(num % (1 << ns[j]) == 0, f"tau integral at j={j}")
        tau = num >> ns[j]
        check(0 <= tau < (1 << (d + 1)), f"tau range at j={j}")
        check(qs[j + 1] == (qs[j] + tau) / (1 << (d + 1)), f"kick recurrence at j={j}")
        # (P5.9) direction: past the pinning scale every lift must vanish
        if (1 << ns[j]) > n:
            check(tau == 0, f"(P5.9) violated: tau_{j} != 0 though 2^N > n")
        if tau == 0:
            check(qs[j + 1] < qs[j], f"q not strictly down on zero edge j={j}")
            check(ms[j + 1] == ms[j], f"m moved on a zero edge j={j}")
            check(Ss[j + 1] / (ms[j] + Ss[j + 1]) > Ps[j],
                  f"P not strictly up on zero edge j={j}")
        taus.append(tau)

    # --- the REALIZED kick-free tail: the pinned segment, where every lift is
    # forced to zero.  Total variation is checked as a telescoping EQUALITY.
    pinned = [j for j in range(len(word)) if (1 << ns[j]) > n]
    tail: dict[str, object] = {"pinned_edges": len(pinned)}
    if len(pinned) >= 2:
        J = pinned[0]
        check(pinned == list(range(J, len(word))), "pinned edges are not a suffix")
        seg = list(range(J, len(word) + 1))
        tvq = sum(abs(qs[i + 1] - qs[i]) for i in seg[:-1])
        tvs = sum(abs(Ss[i + 1] - Ss[i]) for i in seg[:-1])
        tvp = sum(abs(Ps[i + 1] - Ps[i]) for i in seg[:-1])
        check(tvq == qs[J] - qs[seg[-1]], "realized tail: TV(q) != telescoped drop")
        check(tvs == Ss[seg[-1]] - Ss[J], "realized tail: TV(S) != telescoped rise")
        check(tvp == Ps[seg[-1]] - Ps[J], "realized tail: TV(P) != telescoped rise")
        check(tvq < qs[J], "realized tail: TV(q) >= q_J")
        check(len({ms[i] for i in seg}) == 1, "realized tail: m not frozen")
        for i in seg[:-1]:
            check(taus[i] == 0, f"realized tail: lift nonzero at {i}")
            check(qs[i + 1] < qs[i], f"realized tail: q not down at {i}")
            check(Ps[i + 1] > Ps[i], f"realized tail: P not up at {i}")
        tail = {
            "pinned_edges": len(pinned), "first_pinned_block": J,
            "m_frozen": ms[J], "TV_q": str(tvq), "TV_S": str(tvs), "TV_P": str(tvp),
            "q_first": str(qs[J]), "q_last": str(qs[seg[-1]]),
            "P_first": str(Ps[J]), "P_last": str(Ps[seg[-1]]),
        }

    return {
        "z0": z0, "blocks": len(word), "word": word, "N_final": ns[-1],
        "log2_n": round(math.log2(n), 3),
        "kicks": sum(1 for t in taus if t != 0),
        "zero_lift_edges": sum(1 for t in taus if t == 0),
        "realized_kick_free_tail": tail,
        "S_final": str(Ss[-1]), "P_final": str(Ps[-1]), "q_final": str(qs[-1]),
    }


def verify_forced_tail(S_start: Fraction, m: int, N0: int, D0: int,
                       letters: list[int]) -> dict[str, object]:
    """RNEP's / CSD's object: the FORCED zero-kick tail recursion.

    Given a state (q, S, m) at clock (N0, D0) and any in-alphabet letter
    stream, tau_j = 0 forces
        q_{j+1} = q_j / 2^{d_j+1},   S_{j+1} = S_j + 2^{N_j+d_j}/3^{D_{j+1}},
        m_{j+1} = m_j.
    Every tail statement in shape_class_death.md is a statement about this
    recursion, so it is checked here directly.
    """
    q = Fraction(m, 1 << N0)
    S = S_start
    check(S >= 0, "forced tail: S_start negative")
    N, D = N0, D0
    qs, Ss, Ps = [q], [S], [S / (m + S)]
    for d in letters:
        w = Fraction(1 << (N + d), 3 ** (D + d))
        q = q / (1 << (d + 1))
        S = S + w
        N, D = N + d + 1, D + d
        qs.append(q); Ss.append(S); Ps.append(S / (m + S))
        check(w > 0, "forced tail: deposit not positive")

    # deposit ratio law (11)
    for i in range(len(letters) - 1):
        d1 = letters[i + 1]
        ratio = Fraction(2 ** (d1 + 1), 3**d1)
        check(ratio in (Fraction(8, 9), Fraction(16, 27)), f"ratio set at {i}")
        check(ratio <= Fraction(8, 9), f"ratio <= 8/9 at {i}")

    # monotonicity, boundedness, and TV as EQUALITIES (telescoping)
    for i in range(len(qs) - 1):
        check(qs[i + 1] < qs[i], f"forced tail: q not strictly down at {i}")
        check(Ss[i + 1] > Ss[i], f"forced tail: S not strictly up at {i}")
        check(Ps[i + 1] > Ps[i], f"forced tail: P not strictly up at {i}")
        check(Ps[i + 1] < 1, f"forced tail: P left [0,1) at {i}")
    tvq = sum(abs(qs[i + 1] - qs[i]) for i in range(len(qs) - 1))
    tvs = sum(abs(Ss[i + 1] - Ss[i]) for i in range(len(Ss) - 1))
    tvp = sum(abs(Ps[i + 1] - Ps[i]) for i in range(len(Ps) - 1))
    check(tvq == qs[0] - qs[-1], "TV(q) != telescoped drop")
    check(tvs == Ss[-1] - Ss[0], "TV(S) != telescoped rise")
    check(tvp == Ps[-1] - Ps[0], "TV(P) != telescoped rise")
    check(tvq < qs[0], "TV(q) >= q_J")
    check(tvs < 4, "TV(S) >= 4")
    check(tvp < 1, "TV(P) >= 1")

    # state convergence: q -> 0 geometrically, S Cauchy, m frozen
    check(qs[-1] <= qs[0] / Fraction(8) ** len(letters), "q did not contract by 8 per edge")
    tail_gap = Ss[-1] - Ss[len(Ss) // 2]
    check(tail_gap < Fraction(1, 1000), "S increments not visibly exhausted")

    # CSD (ii): a CONTINUOUS, non-Lipschitz reader converges and its
    # one-signed toll telescopes -- finite, no contradiction available.
    def sqrt_lo(x: Fraction) -> Fraction:
        num = (x.numerator << 80) // x.denominator
        r, bit = 0, 1 << 40
        while bit:
            if (r + bit) * (r + bit) <= num:
                r += bit
            bit >>= 1
        return Fraction(r, 1 << 40)

    root = [sqrt_lo(x) for x in qs]
    check(all(root[i + 1] <= root[i] for i in range(len(root) - 1)),
          "sqrt(q) reader not monotone")
    tvr = sum(abs(root[i + 1] - root[i]) for i in range(len(root) - 1))
    check(tvr <= root[0], "sqrt(q) one-signed toll exceeds its range")

    # CSD sharpness: a continuous reader MAY have a nonsummable toll, but only
    # by oscillating -- so it cannot supply the pose's one-signed drift.
    Ns = [N0]
    for d in letters:
        Ns.append(Ns[-1] + d + 1)
    osc = [Fraction((-1) ** i, Ns[i]) for i in range(len(Ns))]
    tvo = sum(abs(osc[i + 1] - osc[i]) for i in range(len(osc) - 1))
    signs = {1 if osc[i + 1] > osc[i] else -1 for i in range(len(osc) - 1)}
    check(len(signs) == 2, "oscillating witness failed to change sign")
    check(tvo > 4 * max(abs(x) for x in osc), "oscillating witness toll too small")
    check(all(abs(x) <= Fraction(1, N0) for x in osc), "oscillating envelope broken")

    return {
        "start_state": {"q": str(qs[0]), "S": str(Ss[0]), "m": m, "N0": N0, "D0": D0},
        "edges": len(letters),
        "letters_2": letters.count(2), "letters_3": letters.count(3),
        "q_last_bits": qs[-1].denominator.bit_length(),
        "S_last_float": float(Ss[-1]), "P_last_float": float(Ps[-1]),
        "TV_q_equals_drop": str(tvq), "TV_S": str(tvs), "TV_P": str(tvp),
        "TV_sqrt_q": str(tvr),
        "TV_oscillating_continuous_reader": float(tvo),
        "osc_envelope_max": float(max(abs(x) for x in osc)),
    }


# ------------------------------------ run calculus / steering (independent)

def run_calculus() -> dict[str, object]:
    """The filed UNIFIED RUN LAW and RUN-EXIT LAW, re-derived independently."""
    letters = []
    for d in (2, 3):
        wcoef = 2 ** (d + 1) - 3**d          # w_d(z) = wcoef*z - 2^d
        tested = 0
        for z in range(4, 30000):
            if v2(z) != d:
                continue
            w = wcoef * z - 2**d
            if w == 0:
                continue
            predicted = v2(w) // (d + 1)
            actual, zz = 0, z
            while v2(zz) == d:
                actual += 1
                zz = block_step(zz, d)
            check(predicted == actual, f"run law d={d} at z={z}: {predicted} vs {actual}")
            cont = v2(zz) in (2, 3)
            e = v2(w) % (d + 1)
            # d=2 is ONLY IF (e=2 exits at depth >= 3, which may leave {2,3});
            # d=3 is IFF (e=2 exits at depth exactly 2).  The filed law's
            # asymmetric phrasing is exactly this, and it is confirmed here.
            if cont:
                check(e == 2, f"run-exit necessity d={d} at z={z}")
                check(v2(zz) == (3 if d == 2 else 2),
                      f"exit depth not the predicted letter d={d} at z={z}")
            if d == 2 and e == 2:
                check(v2(zz) >= 3, f"e=2 exit not deep d=2 at z={z}")
            if d == 3:
                check(cont == (e == 2), f"run-exit law d=3 not an iff at z={z}")
                if e == 3:
                    check(v2(zz) >= 4, f"e=3 exit not >=4 d=3 at z={z}")
            tested += 1
        letters.append({"d": d, "w_coefficient": wcoef, "seeds_tested": tested})

    steering = []
    for r in range(1, 9):
        j = (1 << (3 * r - 1)) - 1
        z = (9 ** (j + 2) - 25) // 4
        check(v2(z + 4) == 3 * r, f"steering LTE r={r}")
        run, zz = 0, z
        while v2(zz) == 2:
            run += 1
            zz = block_step(zz, 2)
        check(run == r, f"steering run length r={r}: got {run}")
        check(v2(zz) not in (2, 3), f"steering exit unexpectedly in alphabet r={r}")
        steering.append({"r": r, "run": run, "v2_z_plus_4": v2(z + 4),
                         "exit_v2_z": v2(zz), "z_bits": z.bit_length()})
    return {"letters": letters, "steering": steering}


def twin_minus_lane(blocks: int = 64) -> dict[str, object]:
    """The minus-lane NO-arm run as a RECURSION (the attack checks a formula)."""
    z, S = 4, Fraction(0)
    N, D = 0, 0
    vals: list[Fraction] = []
    for j in range(blocks):
        check(v2(z) == 2, f"twin left the alphabet at {j}")
        check((9 * z - 4) % 8 == 0, f"twin minus map not integral at {j}")
        z = (9 * z - 4) // 8
        check(z == 4, f"twin fixed point broken at {j}")
        S = S - Fraction(1 << (N + 2), 3 ** (D + 2))   # minus-lane deposit
        N, D = N + 3, D + 2
        P = S / (4 + S)
        check(P == 1 - Fraction(9, 8) ** (j + 1), f"twin signed P formula at {j}")
        check(S == -4 * (1 - Fraction(8, 9) ** (j + 1)), f"twin S formula at {j}")
        vals.append(P)
    check(all(vals[i + 1] < vals[i] for i in range(len(vals) - 1)), "twin P not decreasing")
    check(vals[-1] < -1000, "twin NO-arm not exposed")
    return {"blocks": blocks, "last_P_float": float(vals[-1]),
            "verdict": "plus-lane positivity/boundedness does not transport"}


def main() -> int:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("converge_independent.json")
    rows = eigen_rows()
    search = germ_search()
    z0 = int(str(search["longest_z0"]))
    word = [int(d) for d in search["longest_word"]]  # type: ignore[union-attr]
    print(f"longest germ: z0={z0} blocks={len(word)} word={word}")
    print(f"best pinning margin (bits): {search['best_pinning_margin_bits']} "
          f"germs with a pinned edge: {search['germs_with_a_pinned_edge']} "
          f"most pinned edges: {search['most_pinned_edges']} "
          f"at z0={search['most_pinned_z0']}")
    realized = verify_realized_germ(z0, word)
    pinned_z0 = int(str(search["most_pinned_z0"]))
    pinned_word = [int(d) for d in search["most_pinned_word"]]  # type: ignore[union-attr]
    realized_pinned = verify_realized_germ(pinned_z0, pinned_word)

    # forced tail from the realized germ's terminal clock, continued by an
    # arbitrary in-alphabet letter stream (RNEP's / CSD's quantifier).  The
    # continuation is counterfactual by construction: no in-range integer germ
    # supplies 120 kick-free edges, which is exactly why RNEP must be checked
    # on the forced recursion and not on a realized orbit.
    ns, ds = clocks(word)
    carry = 0
    for j, d in enumerate(word):
        carry = 3**d * carry + (1 << (ns[j] + d))
    letters = [2 if i % 3 else 3 for i in range(120)]
    forced = verify_forced_tail(Fraction(carry, 3 ** ds[-1]), z0,
                                ns[-1], ds[-1], letters)
    calc = run_calculus()
    twin = twin_minus_lane()

    report = {
        "stamp": "167.1",
        "arithmetic": "exact Python int/Fraction",
        "checks": CHECKS,
        "failures": FAILURES,
        "G1_eigen_rows_derived": rows,
        "G2_germ_search": search,
        "G2_realized_germ_longest": realized,
        "G2_realized_germ_most_pinned": realized_pinned,
        "G3_forced_zero_kick_tail": forced,
        "run_calculus_and_steering": calc,
        "twin_minus_lane_recursion": twin,
    }
    out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"checks={CHECKS} failures={len(FAILURES)}")
    for f in FAILURES[:12]:
        print("  FAIL:", f)
    print(f"output={out_path}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
