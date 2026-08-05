#!/usr/bin/env python3
"""Exact evidence for the proposed GAP-A depth-2 return system.

This is author-side, finite evidence.  It does not prove an infinite-orbit
statement.  All load-bearing machine checks use integers or ``Fraction``;
decimal approximations are reporting only.

Normal legs
-----------

* C1/C2: walk every corner chain with odd seed below ``2**census_bits``;
  extract every available depth-2 return, and check the ``(u,r)`` and affine
  return identities against the literal shortcut map.
* C3: synthesize every valuation class q=2,...,31 and check the complete exit
  table, including the exact ODD exit time in the odd-q arm.
* D: check the exact multiplicative form of the logarithmic telescope on every
  extracted return window.  A rational, supercritical reset stream and actual
  finite cylinder representatives check sharpness of the drift coefficient;
  they are explicitly not evidence of an infinite integer trajectory.
* E: independently re-evaluate the DICT identities on finite corner prefixes,
  including a realized prefix and the constant-depth-2 killed skeleton.  This
  is corroboration only; Theorem E is a citation-level composition.
* STRETCH: verify that every reset word in the stated finite sweep is inhabited
  by a positive residue-cylinder representative.  This demonstrates the
  fixed-precision obstruction only at that finite scope.
* F1-prime repair: on every sustaining return edge in the census, verify the
  exact modulo-27 spent-side law, including the two named transitions which
  occupy different lifts of the same forced modulo-9 class.
* F4 repair: construct valid return-domain witnesses with opposite valuation
  parity but the same residue modulo ``2**m`` for every ``3 <= m <= 14`` and
  both parities of the reset.  The finite rows watch the constructive proof;
  they are not its universal warrant.

Five mutation subprocesses must all exit nonzero:

``deposit_sign``
    Replace the affine ``+1`` by ``-1``.  A plus return refutes the mutation,
    while the changed recurrence fixes the twin coordinate of the literal
    ``5 -> 7 -> 10 -> 5`` cycle.
``demand_parity``
    Replace the sustaining demand "odd valuation" by "even valuation"; an
    extracted sustaining return refutes it.
``drift_constant``
    Sharpen alpha/beta by 1/100.  The exact 3^12 > 2^19 reset word of mean 2/5
    lies above the mutated coefficient while remaining supercritical.
``spent_mod27_blind``
    Delete the previous-reset-zero branch from the modulo-27 spent-side law;
    the exact transition ``(0,47) -> (0,53)`` refutes it.
``f4_stride_doubled``
    Double the allowed progression's step.  The resulting even cofactor misses
    an exact-valuation-three class, refuting the mutated coverage statement.

Usage
-----

    python3 return_system.py [--output PATH] [--census-bits 18]
    python3 return_system.py --mutation NAME [--output PATH]
"""

from __future__ import annotations

import argparse
import itertools
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------- primitives

def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def depth(x: int) -> int:
    assert x > 0 and x & 1
    return v2(x + 1)


def raw_hop(x: int) -> tuple[int, int, int]:
    """One odd-anchor block of the literal plus shortcut map."""
    assert x > 0 and x & 1
    d = depth(x)
    m = (x + 1) >> d
    even_value = 3**d * m - 1
    g = v2(even_value)
    return d, g, even_value >> g


def literal_hop(x: int, d: int, g: int) -> int:
    y = x
    for _ in range(d):
        assert y & 1
        y = (3 * y + 1) // 2
    for _ in range(g):
        assert not (y & 1)
        y //= 2
    return y


def admissible(x: int) -> bool:
    if x <= 0 or not (x & 1):
        return False
    d, g, _ = raw_hop(x)
    return d in (1, 2) and g == 1


def is_depth_two_anchor(x: int) -> bool:
    return admissible(x) and depth(x) == 2


def return_parameters(x: int) -> tuple[int, int]:
    """Return ``(r,u)`` when q=v2(3x-1) is even >=4."""
    assert is_depth_two_anchor(x)
    q = v2(3 * x - 1)
    assert q >= 4 and q % 2 == 0
    r = (q - 4) // 2
    u = (3 * x - 1) >> (2 * r + 4)
    assert u & 1
    return r, u


def next_v1_candidate(x: int) -> tuple[int, int, int, list[int]]:
    """Execute a depth-2 hop and its forced depth-1 run.

    The endpoint has v2(y-1)=1.  It is a *candidate* next depth-2 anchor:
    global confinement makes it one, but even q at x alone does not.  The
    counterexample x=27 gives candidate y=31, which is not admissible.
    """
    r, u = return_parameters(x)
    anchors = [x]
    cur = x
    d, g, nxt = raw_hop(cur)
    assert (d, g) == (2, 1)
    assert literal_hop(cur, d, g) == nxt
    cur = nxt
    anchors.append(cur)
    for _ in range(r):
        assert admissible(cur) and depth(cur) == 1
        d, g, nxt = raw_hop(cur)
        assert (d, g) == (1, 1)
        assert literal_hop(cur, d, g) == nxt
        cur = nxt
        anchors.append(cur)
    predicted = 1 + 2 * 3 ** (r + 1) * u
    assert cur == predicted
    assert v2(cur - 1) == 1
    return cur, r, u, anchors


def confinement_chain(x: int, cap: int = 64) -> list[int]:
    out = [x]
    while len(out) <= cap and admissible(out[-1]):
        d, g, nxt = raw_hop(out[-1])
        assert literal_hop(out[-1], d, g) == nxt
        out.append(nxt)
        if nxt == 1:
            break
    return out


def q_witness(q: int) -> int:
    """Positive V=1 integer y with v2(3y-1)=q."""
    assert q >= 2
    want = 2 if q % 2 == 0 else 1  # u mod 3 in 2^q u = -1 (mod 3)
    u = next(t for t in range(1, 12, 2) if t % 3 == want)
    y = (1 + (1 << q) * u) // 3
    assert y & 1 and v2(y - 1) == 1 and v2(3 * y - 1) == q
    return y


# --------------------------------------------------------------- Theorem C

def check_exit_table() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for q in range(2, 32):
        y = q_witness(q)
        d, g, nxt = raw_hop(y)
        assert literal_hop(y, d, g) == nxt
        if q == 2:
            assert y % 8 == 7 and d >= 3 and not admissible(y)
            verdict = "depth >= 3 exit"
        elif q == 3:
            assert y % 16 == 3 and d == 2 and g >= 2 and not admissible(y)
            verdict = "gap >= 2 exit"
        elif q % 2 == 0:
            assert q >= 4 and is_depth_two_anchor(y)
            assert v2(nxt - 1) == q - 3 and (q - 3) % 2 == 1
            # Exact scope: y is admitted and odd-V survives this hop.  The
            # endpoint need not itself be admitted when q=4 (27 -> 31).
            verdict = "current anchor admitted; next V odd"
        else:
            assert q >= 5 and is_depth_two_anchor(y)
            Vp = q - 3
            assert v2(nxt - 1) == Vp and Vp % 2 == 0
            expected_after_nxt = (Vp - 2) // 2
            cur = nxt
            steps = 0
            while admissible(cur):
                cur = raw_hop(cur)[2]
                steps += 1
            assert steps == expected_after_nxt
            verdict = "next V even; ODD exit at exact time"
        rows.append({
            "q": q,
            "y": y,
            "d": d,
            "g": g,
            "next": nxt,
            "verdict": verdict,
        })
    # The qualification in the candidate statement is load-bearing.
    assert is_depth_two_anchor(27)
    candidate, r, u, _ = next_v1_candidate(27)
    assert (r, candidate) == (0, 31) and not admissible(candidate)
    return {
        "q_classes_checked": len(rows),
        "q_range": [2, 31],
        "rows": rows,
        "scope_counterexample": {
            "x": 27,
            "q_even": 4,
            "r": r,
            "u": u,
            "next_V1_candidate": candidate,
            "candidate_admissible": False,
            "lesson": "even q admits the current V=1 anchor and preserves odd V; it does not alone admit the endpoint",
        },
    }


def scan_return_system(bits: int, cap: int = 64) -> dict[str, Any]:
    bound = 1 << bits
    depth_two_seen = 0
    even_q_seen = 0
    admitted_returns = 0
    sustaining_edges = 0
    affine_edges = 0
    windows = 0
    max_window = 0
    max_chain_hops = 0
    first_sustaining: dict[str, int] | None = None
    first_return: dict[str, int] | None = None
    spent_mod27_counts = {"previous_reset_zero": 0, "previous_reset_positive": 0}
    named_mod27_transitions: dict[str, dict[str, int] | None] = {
        "(0,47)->(0,53)": None,
        "(1,5)->(0,17)": None,
    }
    tri_ret_edges = 0
    tri_ret_valuations: set[int] = set()

    for x0 in range(3, bound, 2):
        chain = confinement_chain(x0, cap)
        capped = len(chain) == cap + 1 and admissible(chain[-1]) and chain[-1] != 1
        assert not capped, ("census chain hit cap", x0, chain[-1], cap)
        max_chain_hops = max(max_chain_hops, len(chain) - 1)
        # Every member before the endpoint is an admitted anchor.
        for x in chain[:-1]:
            if not is_depth_two_anchor(x):
                continue
            depth_two_seen += 1
            q = v2(3 * x - 1)
            if q % 2:
                continue
            even_q_seen += 1
            y, r, u, anchors = next_v1_candidate(x)
            assert len(anchors) == r + 2
            if first_return is None:
                first_return = {"x": x, "r": r, "u": u, "candidate": y}
            # If the census chain contains the endpoint as an admitted anchor,
            # C1's "next depth-2 anchor" reading applies.
            if admissible(y):
                assert depth(y) == 2
                admitted_returns += 1
            left = 1 + 3 ** (r + 2) * u
            q_next = v2(3 * y - 1)
            assert q_next == 1 + v2(left)
            demand = v2(left) >= 3 and v2(left) % 2 == 1
            # Demand iff the endpoint itself has even q>=4.  This is the
            # one-return confinement continuation condition.
            assert demand == (q_next >= 4 and q_next % 2 == 0)
            if demand:
                r_next, u_next = return_parameters(y)
                assert left == (1 << (2 * r_next + 3)) * u_next

                # F1-prime's spent-side refinement.  Modulo 27 the previous
                # reset, not a new forward choice, selects the lift:
                #   r=0  -> 1+9u = 19 (mod 27), since u=2 (mod 3);
                #   r>=1 -> 1+3^(r+2)u = 1 (mod 27).
                rhs_mod27 = ((1 << (2 * r_next + 3)) * u_next) % 27
                expected_mod27 = 19 if r == 0 else 1
                assert u % 3 == 2
                assert left % 27 == expected_mod27 == rhs_mod27
                branch = "previous_reset_zero" if r == 0 else "previous_reset_positive"
                spent_mod27_counts[branch] += 1
                transition = (r, u, r_next, u_next)
                if transition == (0, 47, 0, 53):
                    named_mod27_transitions["(0,47)->(0,53)"] = {
                        "previous_r": r,
                        "previous_u": u,
                        "next_r": r_next,
                        "next_u": u_next,
                        "next_u_mod_9": u_next % 9,
                        "next_u_mod_27": u_next % 27,
                        "rhs_mod_27": rhs_mod27,
                    }
                if transition == (1, 5, 0, 17):
                    named_mod27_transitions["(1,5)->(0,17)"] = {
                        "previous_r": r,
                        "previous_u": u,
                        "next_r": r_next,
                        "next_u": u_next,
                        "next_u_mod_9": u_next % 9,
                        "next_u_mod_27": u_next % 27,
                        "rhs_mod_27": rhs_mod27,
                    }
                # (TRI-ret): the image carries its predecessor whole, at every
                # order of 3 -- v_3(z_image - 1) is exactly r + 2 and the
                # cofactor IS u.  The mod-27 split above is this law's mod-27
                # shadow.
                z_image = (1 << (2 * r_next + 3)) * u_next
                val3 = 0
                residue = z_image - 1
                while residue % 3 == 0:
                    residue //= 3
                    val3 += 1
                assert val3 == r + 2
                assert residue == u
                tri_ret_edges += 1
                tri_ret_valuations.add(val3 - r)
                sustaining_edges += 1
                if first_sustaining is None:
                    first_sustaining = {
                        "x": x,
                        "y": y,
                        "r": r,
                        "r_next": r_next,
                        "left_valuation": v2(left),
                    }

                z = (3 * x - 1) // 2
                z_next = (3 * y - 1) // 2
                assert z_image == z_next
                lam = Fraction(3 ** (r + 2), 1 << (2 * r + 3))
                assert Fraction(z_next) == lam * z + 1
                affine_edges += 1

        # Build each maximal window of sustaining depth-2 returns and verify
        # the exact multiplicative telescope (the logarithmic identity before
        # taking logarithms).
        returns: list[tuple[int, int, int]] = []
        for x in chain[:-1]:
            if not is_depth_two_anchor(x):
                continue
            q = v2(3 * x - 1)
            if q >= 4 and q % 2 == 0:
                r, u = return_parameters(x)
                returns.append((x, r, u))
            else:
                returns = []
            if len(returns) >= 2:
                xa, ra, _ = returns[-2]
                xb, _, _ = returns[-1]
                # They must be consecutive return anchors, not merely two
                # depth-2 anchors separated by an exit/re-entry (impossible in
                # one deterministic chain, checked explicitly).
                predicted, _, _, _ = next_v1_candidate(xa)
                if predicted != xb:
                    returns = [returns[-1]]
                    continue
                z0 = (3 * returns[0][0] - 1) // 2
                z_last = (3 * returns[-1][0] - 1) // 2
                product_lam = Fraction(1)
                product_correction = Fraction(1)
                for (xc, rc, _), (xn, _, _) in zip(returns, returns[1:]):
                    zc = (3 * xc - 1) // 2
                    zn = (3 * xn - 1) // 2
                    lam = Fraction(3 ** (rc + 2), 1 << (2 * rc + 3))
                    assert zn - 1 == lam * zc
                    product_lam *= lam
                    product_correction *= Fraction(zn, zn - 1)
                assert Fraction(z_last, z0) == product_lam * product_correction
                windows += 1
                max_window = max(max_window, len(returns) - 1)

    assert first_return is not None
    assert first_sustaining is not None
    assert sustaining_edges > 0 and windows > 0
    assert all(spent_mod27_counts.values())
    assert tri_ret_edges == sustaining_edges and tri_ret_valuations == {2}
    assert all(row is not None for row in named_mod27_transitions.values())
    transition_rows = [row for row in named_mod27_transitions.values() if row is not None]
    assert {row["next_u_mod_9"] for row in transition_rows} == {8}
    assert {row["next_u_mod_27"] for row in transition_rows} == {17, 26}
    return {
        "census_bits": bits,
        "odd_seeds_scanned": bound // 2 - 1,
        "chain_cap": cap,
        "max_chain_hops": max_chain_hops,
        "nontrivial_chains_hitting_cap": 0,
        "depth_two_anchors_seen_with_multiplicity": depth_two_seen,
        "even_q_anchors": even_q_seen,
        "admitted_return_endpoints": admitted_returns,
        "sustaining_C2_edges": sustaining_edges,
        "affine_edges": affine_edges,
        "multiplicative_windows": windows,
        "max_window_edges": max_window,
        "first_return": first_return,
        "first_sustaining": first_sustaining,
        "F1prime_mod27_spent_side": {
            "law": "2^(2*r_next+3)*u_next is 19 mod 27 if r_previous=0, and 1 mod 27 if r_previous>=1",
            "scope": "past-reading restriction on return images; not an additional forward admission demand",
            "counts": spent_mod27_counts,
            "named_transitions": named_mod27_transitions,
        },
        "TRI_ret_exact_3adic_readout": {
            "law": "v_3(z_next - 1) = r_previous + 2 exactly, with cofactor u_previous",
            "scope": "return-coordinate form of (TRI); spent-side at every order, "
                     "so no mod-3^k refinement levies a forward admission demand",
            "edges": tri_ret_edges,
            "valuation_offsets_seen": sorted(tri_ret_valuations),
        },
    }


def f4_exact_valuation_witness(r: int, valuation: int) -> dict[str, int]:
    """Construct an F3-domain state with ``v2(L) == valuation``.

    For fixed ``r``, F1+F3 pins ``u`` to 23 mod 24 when r is even and to
    5 mod 24 when r is odd.  Thus ``L=1+3^(r+2)u`` runs through an arithmetic
    progression of step ``24*3^(r+2)=8*3^(r+3)``.  After division by eight,
    the step is odd and therefore invertible modulo every power of two.
    """
    assert r >= 0 and valuation >= 3
    u0 = 23 if r % 2 == 0 else 5
    base = 1 + 3 ** (r + 2) * u0
    step = 24 * 3 ** (r + 2)
    assert base % 8 == 0 and step == 8 * 3 ** (r + 3)
    reduced_modulus = 1 << (valuation - 2)
    target_reduced = 1 << (valuation - 3)
    reduced_base = base >> 3
    reduced_step = step >> 3
    assert reduced_step & 1
    t = ((target_reduced - reduced_base) * pow(reduced_step, -1, reduced_modulus)) % reduced_modulus
    u = u0 + 24 * t
    L = 1 + 3 ** (r + 2) * u
    assert L % (1 << (valuation + 1)) == 1 << valuation
    assert v2(L) == valuation

    # These checks put the witness inside Theorem F's actual state domain,
    # not merely in the unrestricted set of positive integers.
    X = (1 + (1 << (2 * r + 4)) * u) // 3
    assert 3 * X == 1 + (1 << (2 * r + 4)) * u
    assert is_depth_two_anchor(X)
    assert return_parameters(X) == (r, u)
    Y = 1 + 2 * 3 ** (r + 1) * u
    assert 3 * Y - 1 == 2 * L
    assert admissible(Y)
    return {
        "r": r,
        "u": u,
        "X": X,
        "Y": Y,
        "L": L,
        "valuation": valuation,
        "progression_parameter": t,
    }


def check_f4_domain_witnesses(max_m: int = 14) -> dict[str, Any]:
    """Finite watcher for the universal in-domain progression proof."""
    assert max_m >= 3
    pairs: list[dict[str, Any]] = []
    for r in (0, 1):  # both F3 residue classes; the proof above is for all r
        for m in range(3, max_m + 1):
            first = f4_exact_valuation_witness(r, m)
            second = f4_exact_valuation_witness(r, m + 1)
            assert first["L"] % (1 << m) == second["L"] % (1 << m) == 0
            assert first["valuation"] % 2 != second["valuation"] % 2
            pairs.append({
                "modulus_exponent": m,
                "r": r,
                "first": first,
                "second": second,
            })
    return {
        "m_range": [3, max_m],
        "reset_parities_checked": [0, 1],
        "witness_pairs": len(pairs),
        "pairs": pairs,
        "scope": "finite watcher for the all-r, all-m arithmetic-progression proof; not a finite-to-infinite inference",
    }


# --------------------------------------------------------------- Theorem D

def reset_sharpness() -> dict[str, Any]:
    # Mean reset 2/5.  Exact comparison with c=alpha/beta:
    #   2/5 < c  iff 3^12 > 2^19.
    # The sharpened c-1/100 lies below 2/5 because
    #   c < 41/100 iff 3^241 < 2^382.
    assert 3**12 > 2**19
    assert 3**241 < 2**382
    period = [0, 1, 0, 1, 0]
    assert sum(period) == 2
    multiplier = Fraction(1)
    for r in period:
        multiplier *= Fraction(3 ** (r + 2), 1 << (2 * r + 3))
    assert multiplier == Fraction(3**12, 2**19) and multiplier > 1

    # Abstract affine recurrence: the period map has multiplier >1 and a
    # positive deposit, hence its positive orbit diverges.  Fractions are used
    # deliberately; this is coefficient sharpness for the recurrence class,
    # not an integer-orbit existence claim.
    z = Fraction(16)
    period_values = [z]
    for _ in range(12):
        for r in period:
            z = Fraction(3 ** (r + 2), 1 << (2 * r + 3)) * z + 1
        period_values.append(z)
    assert all(b > a for a, b in zip(period_values, period_values[1:]))

    # Actual finite plus-cylinder witnesses for repeated reset words.  Every
    # horizon gets its own seed; no compatible positive seed across horizons is
    # asserted.  This is the fixed-horizon obstruction in exact form.
    finite: list[dict[str, Any]] = []
    for repeats in (1, 2, 3):
        resets = period * repeats
        blocks = reset_word_blocks(resets)
        D, N, c = block_state(blocks)
        seed = n_min_plain(D, N, c)
        got = extract_resets(seed, len(resets))
        assert got == resets
        finite.append({
            "period_repeats": repeats,
            "reset_count": len(resets),
            "mean": "2/5",
            "seed": seed,
            "cylinder_modulus_exponent": N,
        })
    return {
        "period": period,
        "mean_reset": "2/5",
        "period_multiplier": fraction_text(multiplier),
        "exact_supercritical_certificate": "3^12 > 2^19",
        "exact_mutated_comparison": "3^241 < 2^382, hence c < 41/100 and c-1/100 < 2/5",
        "abstract_period_values": [fraction_text(v) for v in period_values[:4]] + [fraction_text(period_values[-1])],
        "finite_integer_cylinder_witnesses": finite,
        "scope": "sharpness for the affine drift and actual finite prefixes; not an infinite admissible integer trajectory",
    }


# --------------------------------------------------------- DICT / Theorem E

def block_state(blocks: list[tuple[int, int]]) -> tuple[int, int, int]:
    D = N = c = 0
    for d, g in blocks:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
    return D, N, c


def n_min_plain(D: int, N: int, c: int) -> int:
    M = 1 << N
    n = (-c * pow(3**D, -1, M)) % M
    return n if n else M


def n_min_aug(D: int, N: int, c: int, d_next: int) -> int:
    M = 1 << (N + d_next)
    n = (-(c + (1 << N)) * pow(3**D, -1, M)) % M
    return n if n else M


def dict_prefix_rows(blocks: list[tuple[int, int]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for j in range(1, len(blocks)):
        prefix = blocks[:j]
        d_next = blocks[j][0]
        D, N, c = block_state(prefix)
        q, M = 3**D, 1 << N
        n = n_min_plain(D, N, c)
        n_plus = n_min_aug(D, N, c, d_next)
        assert (n_plus - n) % M == 0
        t = (n_plus - n) // M
        assert 0 <= t < 1 << d_next
        x_min = (q * n + c) // M
        assert t == (-(x_min + 1) * pow(q, -1, 1 << d_next)) % (1 << d_next)
        G_num = q * n_plus + c + M
        assert G_num % (M << d_next) == 0
        G = G_num // (M << d_next)
        two_rho = Fraction(q, M)
        Z = Fraction(G, 1) / two_rho
        Gamma = Fraction(c, q)
        Phi = n + Gamma
        eps = Fraction(M, q)
        assert (1 << d_next) * Z == Phi + t * M + eps
        rows.append({
            "j": j,
            "D": D,
            "N": N,
            "n_min": n,
            "n_min_plus": n_plus,
            "t": t,
            "Phi": fraction_text(Phi),
            "Z": fraction_text(Z),
        })
    return rows


def blocks_from_seed(seed: int, cap: int) -> list[tuple[int, int]]:
    blocks: list[tuple[int, int]] = []
    x = seed
    while len(blocks) < cap and admissible(x):
        d, g, nxt = raw_hop(x)
        blocks.append((d, g))
        x = nxt
    return blocks


def check_dict_corner() -> dict[str, Any]:
    # Realized fixed point: exact bounded-coordinate finite control.
    fixed_blocks = [(1, 1)] * 18
    fixed_rows = dict_prefix_rows(fixed_blocks)
    assert all(row["n_min"] == 1 for row in fixed_rows)

    # A long nontrivial realized prefix.  Its cylinder minimum stabilizes at
    # the actual seed once the modulus exceeds it.
    seed = 2_860_929
    realized_blocks = blocks_from_seed(seed, 20)
    assert len(realized_blocks) >= 12
    realized_rows = dict_prefix_rows(realized_blocks)
    stable = [row for row in realized_rows if row["n_min"] == seed]
    assert stable

    # Constant depth 2: killed by Theorem B's plus sign arm.  The finite Phi
    # samples must be strictly increasing; this is corroboration, not proof of
    # asymptotic divergence.
    killed_rows = dict_prefix_rows([(2, 1)] * 20)
    phi_values = [parse_fraction(row["Phi"]) for row in killed_rows]
    assert all(b > a for a, b in zip(phi_values, phi_values[1:]))
    assert killed_rows[-1]["n_min"] > killed_rows[0]["n_min"]
    return {
        "fixed_realizer": {
            "seed": 1,
            "prefixes": len(fixed_rows),
            "n_min_constant": True,
            "last_Phi": fixed_rows[-1]["Phi"],
            "last_Z": fixed_rows[-1]["Z"],
        },
        "nontrivial_realizer_prefix": {
            "seed": seed,
            "blocks": len(realized_blocks),
            "prefixes_after_n_min_stabilizes": len(stable),
            "last_Phi": realized_rows[-1]["Phi"],
            "last_Z": realized_rows[-1]["Z"],
        },
        "constant_depth_2_killed_skeleton": {
            "prefixes": len(killed_rows),
            "Phi_strictly_increasing": True,
            "first_n_min": killed_rows[0]["n_min"],
            "last_n_min": killed_rows[-1]["n_min"],
        },
        "scope": "finite DICT identity spot-checks only; Theorem E consumes the filed tier-0 DICT/L647 statements",
    }


# ----------------------------------------------------------- stretch sweep

def reset_word_blocks(resets: list[int]) -> list[tuple[int, int]]:
    """Corner blocks realizing the reset intervals, plus a terminal odd bit.

    The terminal depth-1 block supplies the odd bit after the final depth-2
    block, certifying that its gap is exactly one.
    """
    blocks: list[tuple[int, int]] = [(2, 1)]
    for r in resets:
        blocks.extend([(1, 1)] * r)
        blocks.append((2, 1))
    blocks.append((1, 1))
    return blocks


def extract_resets(seed: int, count: int) -> list[int]:
    x = seed
    # Find the first depth-2 anchor; reset-word cylinders start there.
    assert is_depth_two_anchor(x)
    out: list[int] = []
    for _ in range(count):
        assert is_depth_two_anchor(x)
        d, g, x = raw_hop(x)
        assert (d, g) == (2, 1)
        r = 0
        while admissible(x) and depth(x) == 1:
            d, g, x = raw_hop(x)
            assert (d, g) == (1, 1)
            r += 1
        assert is_depth_two_anchor(x)
        out.append(r)
    return out


def bounded_reset_cylinders(max_B: int = 3, max_length: int = 4) -> dict[str, Any]:
    counts: dict[str, int] = {}
    largest_seed = 0
    examples: list[dict[str, Any]] = []
    total = 0
    for B in range(max_B + 1):
        local = 0
        for L in range(1, max_length + 1):
            for word in itertools.product(range(B + 1), repeat=L):
                resets = list(word)
                blocks = reset_word_blocks(resets)
                D, N, c = block_state(blocks)
                seed = n_min_plain(D, N, c)
                assert extract_resets(seed, L) == resets
                local += 1
                total += 1
                largest_seed = max(largest_seed, seed)
                if len(examples) < 10:
                    examples.append({"B": B, "resets": resets, "seed": seed, "modulus_exponent": N})
        counts[str(B)] = local
    assert total == sum((B + 1) ** L for B in range(max_B + 1) for L in range(1, max_length + 1))
    return {
        "B_range": [0, max_B],
        "length_range": [1, max_length],
        "reset_words_checked": total,
        "counts_by_B": counts,
        "all_inhabited": True,
        "largest_least_representative": largest_seed,
        "examples": examples,
        "scope": "finite-prefix cylinder fullness; no infinite positive realizer is inferred",
    }


# -------------------------------------------------------------- mutations

def mutation_deposit_sign(output: Path) -> int:
    # First sustaining plus edge from a small exhaustive search.
    witness = None
    for x in range(3, 1 << 15, 2):
        if not is_depth_two_anchor(x) or v2(3 * x - 1) % 2:
            continue
        y, r, _, _ = next_v1_candidate(x)
        if not is_depth_two_anchor(y) or v2(3 * y - 1) % 2:
            continue
        z, zn = (3 * x - 1) // 2, (3 * y - 1) // 2
        lam = Fraction(3 ** (r + 2), 1 << (2 * r + 3))
        if Fraction(zn) != lam * z - 1:
            witness = {"x": x, "y": y, "r": r, "z": z, "z_next": zn}
            break
    if witness is None:
        print("MUTATION SURVIVED deposit_sign: every sustaining edge satisfies z'=lambda(r)z-1")
        return 0

    # Twin cycle: one depth-2 block returns 5 to itself and the minus-sign
    # coordinate z^-=(3x+1)/2 equals 8, fixed by 9z/8-1.
    x = 5
    y = x
    for _ in range(2):
        assert y & 1
        y = (3 * y - 1) // 2
    assert y == 10
    y //= 2
    assert y == 5
    zminus = (3 * x + 1) // 2
    assert zminus == 8 and Fraction(9, 8) * zminus - 1 == zminus
    write_json(output, {
        "mutation": "+1 -> -1 in the return recurrence",
        "plus_counterexample": witness,
        "twin_control": {"cycle": [5, 7, 10, 5], "z_minus": 8, "recurrence": "z'=(9/8)z-1"},
        "verdict": "mutation fired",
    })
    print(f"MUTATION FIRED deposit_sign: plus witness {witness}; twin z^-=8 is fixed")
    return 1


def mutation_demand_parity(output: Path) -> int:
    witness = None
    for x in range(3, 1 << 16, 2):
        if not is_depth_two_anchor(x) or v2(3 * x - 1) % 2:
            continue
        y, r, u, _ = next_v1_candidate(x)
        left = 1 + 3 ** (r + 2) * u
        if v2(left) >= 3 and v2(left) % 2 == 1:
            witness = {"x": x, "y": y, "r": r, "valuation": v2(left)}
            break
    if witness is None:
        print("MUTATION SURVIVED demand_parity: no sustaining witness has odd valuation")
        return 0
    write_json(output, {
        "mutation": "replace odd sustaining valuation by even",
        "counterexample": witness,
        "verdict": "mutation fired",
    })
    print(f"MUTATION FIRED demand_parity: sustaining witness has odd valuation {witness}")
    return 1


def mutation_drift_constant(output: Path) -> int:
    if not (3**12 > 2**19 and 3**241 < 2**382):
        # 3^12 > 2^19 puts 2/5 below c; 3^241 < 2^382 puts c below 41/100.
        print("MUTATION SURVIVED drift_constant: the exact power comparisons failed")
        return 0
    payload = {
        "mutation": "replace c=alpha/beta by c-1/100",
        "counterexample_reset_period": [0, 1, 0, 1, 0],
        "mean": "2/5",
        "supercritical_certificate": "3^12 > 2^19",
        "mutated_failure_certificate": "3^241 < 2^382, so c-1/100 < 2/5 < c",
        "scope": "sharpness of the affine drift coefficient, not existence of an infinite integer return trajectory",
        "verdict": "mutation fired",
    }
    write_json(output, payload)
    print("MUTATION FIRED drift_constant: c-1/100 < 2/5 < c by exact power comparisons")
    return 1


def mutation_spent_mod27_blind(output: Path) -> int:
    # The mutated statement deletes the r_previous=0 branch and predicts 1
    # modulo 27 everywhere.  This exact return edge lands at 19 instead.
    r, u, r_next, u_next = 0, 47, 0, 53
    left = 1 + 3 ** (r + 2) * u
    right = (1 << (2 * r_next + 3)) * u_next
    assert left == right == 424
    if right % 27 == 1:
        print("MUTATION SURVIVED spent_mod27_blind: zero-reset branch was invisible")
        return 0
    payload = {
        "mutation": "replace the two-branch mod-27 spent-side law by residue 1 for every previous reset",
        "counterexample_transition": [r, u, r_next, u_next],
        "rhs_mod_9": right % 9,
        "rhs_mod_27": right % 27,
        "mutated_prediction_mod_27": 1,
        "verdict": "mutation fired",
    }
    write_json(output, payload)
    print("MUTATION FIRED spent_mod27_blind: (0,47)->(0,53) has RHS 19 mod 27")
    return 1


def mutation_f4_stride_doubled(output: Path) -> int:
    # Correct even-r progression: L=208+216t, whose step has valuation 3.
    # Doubling the step makes every term divisible by 16 and destroys the
    # exact-valuation-three class required by the coverage proof.
    r, u0 = 0, 23
    base = 1 + 3 ** (r + 2) * u0
    mutated_step = 48 * 3 ** (r + 2)
    residues = [(base + mutated_step * t) % 16 for t in range(2)]
    if 8 in residues:
        print("MUTATION SURVIVED f4_stride_doubled: doubled stride still reaches valuation 3")
        return 0
    payload = {
        "mutation": "replace the allowed u-step 24 by 48 in the F4 domain progression",
        "r": r,
        "u_base": u0,
        "L_base": base,
        "mutated_L_step": mutated_step,
        "residues_mod_16": residues,
        "missing_exact_valuation_class_mod_16": 8,
        "verdict": "mutation fired",
    }
    write_json(output, payload)
    print("MUTATION FIRED f4_stride_doubled: doubled stride misses L=8 mod 16")
    return 1


def mutation_tri_ret_offset_shifted(output: Path) -> int:
    # The mutated statement claims v_3(z_next - 1) = r_previous + 3, i.e. that
    # the image's 3-adic valuation over-reads the previous reset by one.  The
    # first sustaining edge refutes it exactly.
    r_prev, u_prev, r_next, u_next = 1, 5, 0, 17
    z_next = (1 << (2 * r_next + 3)) * u_next
    assert 1 + 3 ** (r_prev + 2) * u_prev == z_next == 136
    val3, residue = 0, z_next - 1
    while residue % 3 == 0:
        residue //= 3
        val3 += 1
    if val3 == r_prev + 3:
        print("MUTATION SURVIVED tri_ret_offset_shifted: the shifted offset held")
        return 0
    payload = {
        "mutation": "claim v_3(z_next - 1) = r_previous + 3",
        "counterexample_transition": [r_prev, u_prev, r_next, u_next],
        "z_next": z_next,
        "v_3_of_z_next_minus_1": val3,
        "cofactor": residue,
        "mutated_prediction": r_prev + 3,
        "verdict": "mutation fired",
    }
    write_json(output, payload)
    print(f"MUTATION FIRED tri_ret_offset_shifted: v_3({z_next}-1) = {val3}, not {r_prev + 3}")
    return 1


MUTATIONS = {
    "deposit_sign": mutation_deposit_sign,
    "demand_parity": mutation_demand_parity,
    "drift_constant": mutation_drift_constant,
    "spent_mod27_blind": mutation_spent_mod27_blind,
    "f4_stride_doubled": mutation_f4_stride_doubled,
    "tri_ret_offset_shifted": mutation_tri_ret_offset_shifted,
}


# ---------------------------------------------------------------- utilities

def fraction_text(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def parse_fraction(s: str) -> Fraction:
    return Fraction(s)


def jsonify(value: Any) -> Any:
    if isinstance(value, Fraction):
        return fraction_text(value)
    if isinstance(value, dict):
        return {str(k): jsonify(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [jsonify(v) for v in value]
    return value


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(jsonify(data), indent=2, sort_keys=True) + "\n")


def run_mutations(output: Path, census_bits: int) -> dict[str, Any]:
    log_dir = output.parent / "mutations"
    log_dir.mkdir(parents=True, exist_ok=True)
    rows: dict[str, Any] = {}
    for name in MUTATIONS:
        mutation_output = log_dir / f"{name}.json"
        cmd = [sys.executable, str(Path(__file__).resolve()),
               "--mutation", name, "--output", str(mutation_output),
               "--census-bits", str(census_bits)]
        proc = subprocess.run(cmd, text=True, capture_output=True)
        (log_dir / f"{name}.log").write_text(proc.stdout + proc.stderr)
        assert proc.returncode != 0, f"mutation {name} did not fire"
        assert "MUTATION FIRED" in proc.stdout, f"mutation {name} did not report firing"
        assert mutation_output.exists(), f"mutation {name} wrote no artifact"
        # report paths relative to the report's own directory so two honest
        # re-runs from different locations stay byte-identical
        rows[name] = {
            "returncode": proc.returncode,
            "output": str(Path("mutations") / f"{name}.json"),
            "log": str(Path("mutations") / f"{name}.log"),
        }
    return rows


# ------------------------------------------------------------------- driver

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=HERE / "output" / "return_system.json")
    parser.add_argument("--census-bits", type=int, default=18)
    parser.add_argument("--mutation", choices=sorted(MUTATIONS))
    args = parser.parse_args(argv)

    if args.mutation:
        return MUTATIONS[args.mutation](args.output)

    assert 12 <= args.census_bits <= 22
    result = {
        "status": "PASS",
        "standing": "finite author-side exact evidence; no verification tier",
        "C3_exit_table": check_exit_table(),
        "C1_C2_return_census": scan_return_system(args.census_bits),
        "D_drift_sharpness": reset_sharpness(),
        "F4_in_domain_noncongruence_witnesses": check_f4_domain_witnesses(),
        "E_DICT_spot_checks": check_dict_corner(),
        "bounded_reset_obstruction": bounded_reset_cylinders(),
    }
    result["mutations"] = run_mutations(args.output, args.census_bits)
    write_json(args.output, result)
    print(
        "RETURN SYSTEM PASS: exact C1/C2 returns, corrected C3 table, D telescope/sharpness, "
        "TRI-ret exact readout and its mod-27 spent-side shadow, in-domain F4 witnesses, "
        "finite DICT checks, bounded-reset cylinders; 6/6 mutations red; finite scope only."
    )
    print(f"output: {args.output}")
    return 0



if __name__ == "__main__":
    sys.exit(main())
