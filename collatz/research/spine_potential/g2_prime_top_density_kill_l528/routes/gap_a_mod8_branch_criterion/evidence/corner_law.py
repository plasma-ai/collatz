#!/usr/bin/env python3
"""Exact evidence for the CONVERGE-pass corner laws on GAP A (stamp 103.1).

Deterministic, standard-library only, exact integer arithmetic (no floats
anywhere in a load-bearing check).  The normal run establishes:

* (ADM)  the corner-admission law at modulus 16, exhaustively on residues;
* (LET)  the letter law: the depth letter of an admissible anchor is a
         function of v_2(x-1) alone;
* (DROP) the depth-1 step drops v_2(x-1) by exactly 2, and the depth-2 step's
         valuation transfer v_2(x'-1) = 1 + v_2(3s+2), s = (x-11)/16;
* (ODD)  the odd-valuation law: an admissible anchor with v_2(x-1) even leaves
         the corner after exactly (v_2(x-1)-2)/2 further steps.  Hence a
         corner-confined orbit has v_2(x_n-1) odd at every n;
* (V3)   the modulus-9 letter readout: for n >= 1 the letter at step n is 1 iff
         x_{n+1} = 1 mod 9 and 2 iff x_{n+1} = 4 mod 9, and v_3(x_n-1) equals
         1 plus the length of the depth-1 run immediately preceding n;
* (CEN)  an exhaustive corner-confinement census over the odd integers below a
         bound, with the minimal witness at every attained length;
* (CNT)  the exact survivor count 2^{K-1}(3/8)^n for 4n <= K -- AGGREGATE, and
         fenced out of every kill step;
* (E1*)  the exact recursion R_{N+1} = R_N(1 + (2^{g_N}-1)/(m_N 3^{d_N})) with
         R_N = m_0 + S_N, its contraction R_{N+1}/2^{H_{N+1}} <= (1/3)R_N/2^{H_N},
         and hence the effective onset N > log_3 m_0 for (E1)'s hypothesis;
* (NTS)  the sharpened Theorem B subcritical leg: a subcritical period makes
         the tame set infinite, so NT fails with no realizer and no exactness;
* (TWIN) the twin control: ODD's form transports to 3x-1 and is SATISFIED by the
         twin's realized cycle 5 -> 7 -> 10 -> 5, so ODD is a necessary
         condition and never a kill.

Three mutations of load-bearing code must each exit nonzero:

* ``odd_law``   -- assert that even v_2(x-1) survives; a counterexample must be
                   produced from the real step function;
* ``adm_law``   -- widen the admission law to x = 3 mod 16 and require the real
                   step function to contradict it;
* ``onset``     -- sharpen the 1/3 contraction to 1/4; the trivial cycle attains
                   1/3 exactly and refutes it.

Usage:
    corner_law.py [--output PATH] [--census-bits K] [--mutation NAME]
"""

from __future__ import annotations

import argparse
import itertools
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------- primitives

INF = float("inf")


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v2(0) is not finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_ext(n: int) -> int | float:
    """v_2 with the convention v_2(0) = infinity (only x=1 needs it: w = 0)."""
    return INF if n == 0 else v2(n)


def v3(n: int) -> int:
    """3-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("v3(0) is not finite")
    n = abs(n)
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def depth(x: int) -> int:
    """d = v_2(x+1): the number of shortcut-odd steps from the odd anchor x."""
    assert x & 1
    return v2(x + 1)


def raw_hop(x: int) -> tuple[int, int, int]:
    """One anchor hop of the shortcut map, unrestricted.

    Returns (d, g, next_anchor) with d odd steps then g halvings.  This is the
    ground truth: it runs the shortcut map itself, with no corner assumption.
    """
    assert x & 1 and x > 0
    d = depth(x)
    m = (x + 1) >> d
    y = 3**d * m - 1                    # after exactly d odd shortcut steps
    g = v2(y)
    return d, g, y >> g


def shortcut_orbit_check(x: int, d: int, g: int, nxt: int) -> None:
    """Confirm raw_hop against the literal shortcut map, step by step."""
    y = x
    for _ in range(d):
        assert y & 1
        y = (3 * y + 1) // 2
    for _ in range(g):
        assert y % 2 == 0
        y //= 2
    assert y == nxt


def admissible(x: int) -> bool:
    """x lies in the corner set A: its own depth letter is legal and its gap is one.

    A := {x odd > 0 : v_2(x+1) in {1,2} and g(x) = 1}.  Corner-confinement is
    the chain condition "every anchor of the orbit lies in A" — the next
    anchor's depth is constrained by ITS membership in A, never by this test,
    which is what makes A a set characterised at modulus 16.
    """
    if not (x & 1) or x <= 0:
        return False
    d, g, _ = raw_hop(x)
    return d in (1, 2) and g == 1


def corner_step(x: int) -> int | None:
    """Next corner anchor, or None when the orbit leaves the corner."""
    return raw_hop(x)[2] if admissible(x) else None


def confinement_length(x: int, cap: int) -> tuple[int, int]:
    """Number of corner steps taken from x before leaving, capped."""
    n = 0
    while n < cap:
        nxt = corner_step(x)
        if nxt is None:
            break
        x = nxt
        n += 1
    return n, x


# ------------------------------------------------------- (ADM) and (LET)

def admission_and_letter_law(bits: int) -> dict[str, object]:
    """Exhaust the residues: admissibility is mod 16, the letter reads v_2(x-1)."""
    modulus = 1 << bits
    assert bits >= 5
    checked = 0
    admissible_residues: set[int] = set()
    for x in range(1, modulus, 2):
        ok = admissible(x)
        predicted = (x % 8 == 1) or (x % 16 == 11)
        assert ok == predicted, (x, ok, predicted)
        checked += 1
        if ok:
            admissible_residues.add(x % 16)
            # (LET): the letter is a function of v_2(x-1) alone.
            w = x - 1
            d = depth(x)
            if v2_ext(w) >= 3:
                assert d == 1, (x, v2_ext(w), d)
            else:
                assert v2(w) == 1 and w % 16 == 10, (x, v2(w))
                assert d == 2, (x, v2(w), d)
    return {
        "odd_residues_checked": checked,
        "modulus": modulus,
        "admissible_classes_mod_16": sorted(admissible_residues),
        "law": "admissible <=> x = 1 (mod 8) or x = 11 (mod 16)",
        "letter_law": "v_2(x-1) >= 3 => d=1;  v_2(x-1) = 1 => d=2;  v_2(x-1) = 2 => dead",
    }


# ------------------------------------------------------- (DROP) and (ODD)

def valuation_transfer(bound: int) -> dict[str, object]:
    """The exact valuation transfer on both branches."""
    one_steps = 0
    two_steps = 0
    for x in range(1, bound, 2):
        if not admissible(x):
            continue
        nxt = corner_step(x)
        assert nxt is not None
        w, w_next = x - 1, nxt - 1
        if w_next == 0:                              # only the fixed point x=1
            assert x == 1 and nxt == 1
            continue
        if v2(w) >= 3:                               # depth-1 branch
            assert w_next == 3 * w // 4
            assert v2(w_next) == v2(w) - 2, (x, v2(w), v2(w_next))
            assert v3(w_next) == v3(w) + 1
            one_steps += 1
        else:                                        # depth-2 branch
            assert v2(w) == 1
            assert w_next == (9 * w + 6) // 8
            s = (x - 11) // 16
            assert 3 * s + 2 == (3 * x - 1) // 16, x
            assert v2(w_next) == 1 + v2(3 * s + 2), (x, s, v2(w_next))
            # the block transfer in its closed form: v_2(x'-1) = v_2(3x-1) - 3
            assert v2(w_next) == v2(3 * x - 1) - 3, (x, v2(w_next), v2(3 * x - 1))
            assert v3(w_next) == 1, (x, v3(w_next))
            two_steps += 1
    return {
        "depth_1_hops_checked": one_steps,
        "depth_2_hops_checked": two_steps,
        "depth_1_transfer": "w -> 3w/4, so v_2 drops by exactly 2 and v_3 rises by exactly 1",
        "depth_2_transfer": "w -> (9w+6)/8, v_2(w') = 1 + v_2(3s+2) with s=(x-11)/16, v_3(w')=1",
        "block_transfer_closed_form": "at a letter-2 anchor, v_2(x'-1) = v_2(3x-1) - 3, so "
                                      "survival (odd v_2(x'-1)) <=> v_2(3x-1) is EVEN",
    }


def odd_valuation_law(bound: int, max_valuation: int, assert_even_survives: bool = False) -> dict[str, object]:
    """Even v_2(x-1) dies after exactly (v_2(x-1)-2)/2 steps.

    ``assert_even_survives`` is the mutation: it asserts the opposite and must
    be contradicted by the real step function.
    """
    witnesses: list[dict[str, int]] = []
    even_seen: dict[int, int] = {}
    checked = 0
    for x in range(1, bound, 2):
        if x == 1 or not admissible(x):
            continue
        V = v2(x - 1)
        if V % 2:
            continue
        assert V >= 4, (x, V)
        expected = (V - 2) // 2
        got, last = confinement_length(x, expected + 8)
        if assert_even_survives:
            assert got > expected, ("mutation refuted", x, V, got, expected)
        assert got == expected, (x, V, got, expected)
        checked += 1
        even_seen.setdefault(V, x)
        if len(witnesses) < 8:
            witnesses.append({"x": x, "v2_x_minus_1": V, "steps_survived": got, "exit_anchor": last})
    # Synthetic large even valuations, one residue class each.
    synthetic: list[dict[str, int]] = []
    for V in range(4, max_valuation + 1, 2):
        x = (1 << V) + 1
        assert v2(x - 1) == V and admissible(x)
        expected = (V - 2) // 2
        got, last = confinement_length(x, expected + 8)
        assert got == expected, (x, V, got, expected)
        synthetic.append({"x": x, "v2_x_minus_1": V, "steps_survived": got})
    return {
        "even_valuation_anchors_checked": checked,
        "least_witness_per_even_valuation": {str(k): v for k, v in sorted(even_seen.items())},
        "sample_witnesses": witnesses,
        "synthetic_2_pow_V_plus_1": synthetic,
        "law": "admissible x with v_2(x-1) even leaves the corner after exactly (v_2(x-1)-2)/2 steps",
        "corollary": "corner-confined forever => v_2(x_n - 1) odd for every n",
    }


# ------------------------------------------------------------------ (V3)

def mod9_letter_readout(bound: int) -> dict[str, object]:
    """The modulus-9 letter readout, and the v_3 run identity after the first 2.

    Both laws need `v_3(x_n - 1) >= 1`, which holds from the first hop onward
    (each branch multiplies `w = x-1` by 3), so the readout is asserted from
    step 1 and the run identity only after the first depth-2 letter has fixed
    `v_3 = 1` exactly.
    """
    reads = 0
    run_checks = 0
    for x0 in range(1, bound, 2):
        if not admissible(x0) or x0 == 1:
            continue
        x = x0
        run = 0
        seen_two = False
        step = 0
        while step < 24 and admissible(x) and x != 1:
            letter = depth(x)
            nxt = corner_step(x)
            assert nxt is not None
            if step >= 1 and seen_two:
                assert v3(x - 1) == 1 + run, (x0, step, x, v3(x - 1), run)
                run_checks += 1
            if step >= 1:
                # v_3(x-1) >= 1 here, so the readout is exact.
                assert v3(x - 1) >= 1, (x0, step, x)
                assert nxt % 9 == (1 if letter == 1 else 4), (x, letter, nxt % 9)
                reads += 1
            if letter == 1:
                run += 1
            else:
                run = 0
                seen_two = True
            x = nxt
            step += 1
    assert reads > 0 and run_checks > 0
    return {
        "letter_readouts": reads,
        "v3_run_identities": run_checks,
        "law": "for n >= 1: letter 1 => x_{n+1} = 1 (mod 9); letter 2 => x_{n+1} = 4 (mod 9)",
        "v3_law": "after the first depth-2 letter, v_3(x_n - 1) = 1 + (depth-1 run "
                  "length immediately preceding n)",
        "scope": "both need v_3(x_n - 1) >= 1, which fails only at the seed anchor n = 0",
    }


# ------------------------------------------------------------------ (CEN)

def confinement_census(bits: int, cap: int = 64) -> dict[str, object]:
    """Exhaustive corner-confinement length over odd x < 2^bits."""
    bound = 1 << bits
    best = 0
    least_witness: dict[int, int] = {}
    survivors_at: dict[int, int] = {}
    capped: list[int] = []
    for x in range(1, bound, 2):
        n, _ = confinement_length(x, cap)
        if x == 1:
            capped.append(x)
            continue
        least_witness.setdefault(n, x)
        for k in range(n + 1):
            survivors_at[k] = survivors_at.get(k, 0) + 1
        best = max(best, n)
    assert capped == [1], capped        # the trivial cycle is the only capped x

    # (CNT) exact survivor count.  Surviving n steps pins x to one residue class
    # modulo 2^{M(pi)}, M(pi) = (d_{n-1}+2) + sum_{i<n-1}(d_i+1) = n + Delta_n + 1,
    # one class per code; summing 2^{K-M} over the 2^n codes gives
    # 2^{K-1} sum_codes 2^{-n-Delta} = 2^{K-1}(1/4 + 1/8)^n = 2^{K-1}(3/8)^n.
    # The identity is exact while every code's modulus fits: 4n <= K (and the
    # value is an integer while 3n <= K-1).  x = 1 is excluded from the census.
    counting_law: dict[str, object] = {}
    for n in sorted(int(k) for k in survivors_at):
        if 4 * n <= bits and 3 * n <= bits - 1:
            predicted = 3**n * 2 ** (bits - 1 - 3 * n)
            assert survivors_at[n] + 1 == predicted, (n, survivors_at[n], predicted)
            counting_law[str(n)] = {"measured_plus_x_1": survivors_at[n] + 1,
                                    "predicted": predicted, "exact": True}
        else:
            counting_law[str(n)] = {"measured_plus_x_1": survivors_at[n] + 1,
                                    "predicted_float_only": 2 ** (bits - 1) * (3 / 8) ** n,
                                    "exact": False}
    return {
        "bits": bits,
        "counting_law": counting_law,
        "counting_law_statement": "#{odd x < 2^K corner-confined for n steps} = 2^{K-1}(3/8)^n"
                                  " whenever 4n <= K; AGGREGATE — fenced out of every kill step",
        "odd_x_scanned": bound // 2,
        "cap": cap,
        "max_length_excluding_x_1": best,
        "least_witness_per_length": {str(k): v for k, v in sorted(least_witness.items())},
        "survivor_counts_by_step": {str(k): v for k, v in sorted(survivors_at.items())},
        "capped_forever": capped,
    }


# ----------------------------------------------------------------- (E1*)

def e1_effective_onset(seeds: list[int], hops: int, ratio: Fraction = Fraction(1, 3)) -> dict[str, object]:
    """The effective onset for (E1)'s hypothesis, with no boundedness assumption.

    With R_N := m_0 + S_N the realization identity 2^{H_N} m_N = 3^{D_N} m_0 + C_N
    gives R_N = (2^{H_N}/3^{D_N}) m_N, hence the exact recursion

        R_{N+1} = R_N (1 + (2^{g_N} - 1)/(m_N 3^{d_N})),

    and since m_N >= 1, d_N >= 1, g_N >= 1, d_{N+1} >= 1,

        R_{N+1}/2^{H_{N+1}} <= (1/3) R_N/2^{H_N},

    so R_N/2^{H_N} <= m_0 3^{-N} and (E1) applies at every N > log_3 m_0.
    The 1/3 is tight: the trivial cycle attains it at every hop.
    """
    rows: list[dict[str, object]] = []
    tight_hops = 0
    for x in seeds:
        assert x & 1 and x > 0
        D = H = C = 0
        m0 = (x + 1) >> depth(x)
        p = 1
        while 3**p <= m0:
            p += 1
        onset_bound = p                              # least N with 3^N > m_0
        first_ok: int | None = None
        anchor = x
        for N in range(hops):
            d, g, nxt = raw_hop(anchor)
            shortcut_orbit_check(anchor, d, g, nxt)
            d_next = depth(nxt)
            m = (anchor + 1) >> d
            # the realization identity, exactly
            assert (1 << H) * m == 3**D * m0 + C, ("realization identity", x, N)
            S = Fraction(C, 3**D)
            R = m0 + S
            assert R == Fraction(1 << H, 3**D) * m, ("R identity", x, N)
            if (1 << H) > R and first_ok is None:
                first_ok = N
            # the exact recursion and the contraction of R/2^H
            C_next = 3**d * C + (1 << H) * ((1 << g) - 1)
            D_next, H_next = D + d, H + g + d_next
            S_next = Fraction(C_next, 3**D_next)
            R_next = m0 + S_next
            assert R_next == R * (1 + Fraction((1 << g) - 1, m * 3**d)), ("recursion", x, N)
            lhs = Fraction(R_next, 1 << H_next)
            rhs = ratio * Fraction(R, 1 << H)
            assert lhs <= rhs, ("contraction bound violated", x, N, lhs, rhs)
            if lhs == rhs:
                tight_hops += 1
            C, D, H, anchor = C_next, D_next, H_next, nxt
        assert first_ok is not None and first_ok <= onset_bound, (x, first_ok, onset_bound)
        rows.append({
            "seed_anchor": x,
            "m_0": m0,
            "first_index_with_2^H_gt_R_N": first_ok,
            "log_3_m0_onset_bound": onset_bound,
            "hops": hops,
        })
    return {
        "contraction_ratio": str(ratio),
        "tight_hops": tight_hops,
        "law": "R_{N+1} = R_N (1 + (2^{g_N}-1)/(m_N 3^{d_N})) and R_{N+1}/2^{H_{N+1}} <= (1/3) R_N/2^{H_N}",
        "conclusion": "(E1)'s hypothesis 2^{H_N} > m_0 + S_N holds at every N > log_3 m_0,"
                      " for every positive-integer realization, with no bounded-S_N hypothesis",
        "rows": rows,
    }


def fixed_point_facts() -> dict[str, object]:
    """Two one-line consequences of the branch maps' fixed points.

    (i) 1 has no corner predecessor but itself: letter 1 sends x -> 1 only for
        x = 1, and letter 2's preimage of 1 is 1/3, not an integer.  So a
        corner-confined orbit other than the constant orbit at 1 never reaches 1.
    (ii) No corner-confined positive orbit has an eventually constant code: the
        letter-1 map's fixed point is 1 and the letter-2 map's is -5, so an
        eventually constant tail forces the orbit onto one of them, and -5 is not
        positive.  (This is the constant-pattern case of Theorem B, re-derived in
        the value coordinate.)
    """
    # (i)
    preimages_of_1 = []
    for x in range(1, 1 << 14, 2):
        if admissible(x) and corner_step(x) == 1:
            preimages_of_1.append(x)
    assert preimages_of_1 == [1], preimages_of_1
    assert Fraction(3 * 1 + 1, 4) == 1                    # letter-1 fixed point
    assert Fraction(8 * 1 - 5, 9) == Fraction(1, 3)       # letter-2 preimage of 1
    # (ii)
    assert Fraction(9 * -5 + 5, 8) == -5                  # letter-2 fixed point
    return {
        "corner_preimages_of_1_below_2^14": preimages_of_1,
        "letter_1_fixed_point": 1,
        "letter_2_fixed_point": -5,
        "consequence_i": "a corner-confined orbit other than the constant orbit at 1 never reaches 1",
        "consequence_ii": "no corner-confined positive orbit has an eventually constant code",
    }


# --------------------------------------------------------- twin control

def twin_control() -> dict[str, object]:
    """ODD's form transports to 3x-1, and the twin's realized cycle satisfies it.

    On the minus lane the anchor form is x = 2^d m + 1 with d = v_2(x-1), so the
    linearising shift is w^- = x+1 and letter 1 again gives w^-' = 3 w^-/4.  The
    twin therefore has a corner-confined orbit -- the realized cycle
    5 -> 7 -> 10 -> 5 -- whose valuations are odd.  ODD is consequently a
    NECESSARY condition and not a kill: an instrument closing GAP A from ODD
    alone would also kill this cycle and be false.
    """
    def twin_hop(x: int) -> tuple[int, int, int]:
        assert x & 1 and x > 1
        d = v2(x - 1)
        m = (x - 1) >> d
        y = 3**d * m + 1
        g = v2(y)
        return d, g, y >> g

    def twin_literal(x: int, d: int, g: int) -> int:
        y = x
        for _ in range(d):
            assert y & 1
            y = (3 * y - 1) // 2
        for _ in range(g):
            assert y % 2 == 0
            y //= 2
        return y

    rows: list[dict[str, object]] = []
    for x in (5, 7):
        d, g, nxt = twin_hop(x)
        assert twin_literal(x, d, g) == nxt, x
        assert d in (1, 2) and g == 1, (x, d, g)          # corner-confined on the twin
        assert v2(x + 1) % 2 == 1, (x, v2(x + 1))         # ODD is SATISFIED here
        rows.append({"twin_anchor": x, "d": d, "g": g, "next": nxt,
                     "v2_x_plus_1": v2(x + 1)})
    # letter-1 transfer on the twin: w^- = x+1 obeys the same 3w/4 law
    for x in (7, 15, 31):
        d, g, nxt = twin_hop(x)
        if d == 1 and g == 1:
            assert (nxt + 1) == 3 * (x + 1) // 4, x
    # the plus lane's constant-letter-2 attempt dies at once: 11 -> 13, v_2 = 2
    d, g, nxt = raw_hop(11)
    assert (d, g, nxt) == (2, 1, 13) and v2(13 - 1) == 2 and not admissible(13)
    return {
        "twin_corner_cycle": rows,
        "verdict": "ODD transports in form to 3x-1 and is SATISFIED by the twin's realized "
                   "cycle 5 -> 7 -> 10 -> 5; it is a necessary condition, never a kill",
        "plus_lane_constant_two_attempt": {"x": 11, "next": nxt, "v2_next_minus_1": 2,
                                           "dies_immediately": True},
    }


# ----------------------------------------------------------------- (NTS)

def nt_subcritical_leg(max_period: int = 10) -> dict[str, object]:
    """A subcritical period makes NT's tame set infinite: no realizer needed."""
    subcritical = 0
    supercritical = 0
    tame_checks = 0
    for L in range(1, max_period + 1):
        for pattern in itertools.product((1, 2), repeat=L):
            Delta = sum(pattern)
            E = L + Delta
            if 3**Delta < 2**E:
                subcritical += 1
                for k in range(1, 6):
                    # N = kE steps carry O_r(N) = k*Delta odd steps.
                    assert 3 ** (k * Delta) <= 2 ** (k * E), (pattern, k)
                    tame_checks += 1
            else:
                supercritical += 1
                assert 3**Delta > 2**E
    return {
        "max_period": max_period,
        "subcritical_patterns": subcritical,
        "supercritical_patterns": supercritical,
        "tame_membership_checks": tame_checks,
        "law": "3^Delta < 2^E => 3^{O_r(kE)} <= 2^{kE+W} for every k and every W >= 0,"
               " so T_{r,W} is infinite and NT(n) fails without any realizer",
    }


# ------------------------------------------------------------- mutations

def mutation_odd_law(output: Path) -> int:
    """Assert that even v_2(x-1) survives; the real step function refutes it."""
    try:
        odd_valuation_law(1 << 12, 12, assert_even_survives=True)
    except AssertionError as exc:
        payload = {
            "mutation": "assert even v_2(x-1) survives the corner",
            "refutation": str(exc.args[0]) if exc.args else "",
            "expected_failure": "the odd-valuation law is load-bearing",
        }
        write_json(output, payload)
        print(f"MUTATION FIRED odd_law: {payload['refutation']}")
        return 1
    print("MUTATION DID NOT FIRE odd_law")
    return 0


def mutation_adm_law(output: Path) -> int:
    """Widen the admission law to x = 3 (mod 16) and let raw_hop refute it."""
    bad = []
    for x in range(3, 1 << 12, 16):
        d, g, nxt = raw_hop(x)
        if not (d in (1, 2) and g == 1 and depth(nxt) in (1, 2)):
            bad.append({"x": x, "d": d, "g": g})
        if len(bad) >= 4:
            break
    write_json(output, {
        "mutation": "admit x = 3 (mod 16) as a corner anchor",
        "counterexamples": bad,
        "expected_failure": "x = 3 (mod 16) has gap g >= 2, so it is not a gap-one anchor",
    })
    if bad:
        print(f"MUTATION FIRED adm_law: {len(bad)} anchors at 3 mod 16 have gap != 1, "
              f"first {bad[0]}")
        return 1
    print("MUTATION DID NOT FIRE adm_law")
    return 0


def mutation_onset(output: Path) -> int:
    """Replace the (4/3) growth constant by 1; a realized word must violate it."""
    try:
        e1_effective_onset([1, 27, 41], 8, ratio=Fraction(1, 4))
    except AssertionError as exc:
        payload = {
            "mutation": "sharpen the contraction of R_N/2^{H_N} from 1/3 to 1/4",
            "refutation": str(exc.args[0]) if exc.args else "",
            "expected_failure": "the 1/3 contraction is tight -- the trivial cycle attains it",
        }
        write_json(output, payload)
        print(f"MUTATION FIRED onset: {payload['refutation']}")
        return 1
    print("MUTATION DID NOT FIRE onset")
    return 0


MUTATIONS = {
    "odd_law": mutation_odd_law,
    "adm_law": mutation_adm_law,
    "onset": mutation_onset,
}


# ------------------------------------------------------------------ driver

def write_json(path: Path, data: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def normal_run(output: Path, census_bits: int) -> int:
    report: dict[str, object] = {
        "arithmetic": "CPython arbitrary-precision integers and Fraction; no floats",
        "admission_and_letter_law": admission_and_letter_law(12),
        "valuation_transfer": valuation_transfer(1 << 14),
        "odd_valuation_law": odd_valuation_law(1 << 14, 40),
        "mod9_letter_readout": mod9_letter_readout(1 << 12),
        "confinement_census": confinement_census(census_bits),
        "e1_effective_onset": e1_effective_onset([1, 27, 41, 91, 1041, 65_537], 12),
        "nt_subcritical_leg": nt_subcritical_leg(10),
        "fixed_point_facts": fixed_point_facts(),
        "twin_control": twin_control(),
    }

    mutation_results: dict[str, object] = {}
    for name in MUTATIONS:
        target = output.with_name(f"{output.stem}.{name}.json")
        run = subprocess.run(
            [sys.executable, str(Path(__file__).resolve()), "--mutation", name,
             "--output", str(target)],
            capture_output=True, text=True, check=False,
        )
        assert run.returncode != 0, f"mutation {name} failed to turn red: {run.stdout}{run.stderr}"
        assert "MUTATION FIRED" in run.stdout, (name, run.stdout, run.stderr)
        mutation_results[name] = {
            "returncode": run.returncode,
            "stdout": run.stdout.strip(),
            "witness": json.loads(target.read_text()),
        }
    report["mutations"] = mutation_results
    report["verdict"] = "PASS"
    write_json(output, report)

    census = report["confinement_census"]
    print(
        "CORNER LAW PASS: "
        f"{report['admission_and_letter_law']['odd_residues_checked']} residues for the mod-16 "
        f"admission law; "
        f"{report['valuation_transfer']['depth_1_hops_checked']}+"
        f"{report['valuation_transfer']['depth_2_hops_checked']} valuation transfers; "
        f"{report['odd_valuation_law']['even_valuation_anchors_checked']} even-valuation deaths at "
        f"the predicted exit time; "
        f"{census['odd_x_scanned']} odd x censused, max confinement "
        f"{census['max_length_excluding_x_1']} excluding x=1; "
        f"{len(MUTATIONS)}/{len(MUTATIONS)} mutations red"
    )
    print(f"artifact: {output}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parent / "output" / "corner_law.json")
    parser.add_argument("--census-bits", type=int, default=20)
    parser.add_argument("--mutation", choices=sorted(MUTATIONS))
    args = parser.parse_args()
    if args.mutation:
        return MUTATIONS[args.mutation](args.output)
    return normal_run(args.output, args.census_bits)


if __name__ == "__main__":
    raise SystemExit(main())
