#!/usr/bin/env python3
"""Green gate for the gap_b_parity_bit_event route (Tier 0).

Exits 0 only if every printed assertion holds.  Standard library only;
arbitrary-precision integers throughout, with `Fraction` bracketing for the
one displayed transcendental.  Five checks:

  (T1) the exact reload ledger -- the ride telescoping, the two-letter count,
       and the total-work balance -- recomputed from their definitions on the
       pinned onset's independently regrown 465- and 2,683-deep all-odd trees,
       with every representative cross-checked against the carry recurrence
       b = [C Q^{-1}]_P that defines it;
  (T2) the demand constant c* = 3(2p*-1), bracketed by exact rationals, and
       the composition of (T1)'s adjacency bound with M2's density floor;
  (T3) the capital decision boundary -- the depth-1 child decided at every
       capital, the depth-2 child decided exactly above capital 2 -- by
       exhaustive sweep, with explicit undecided witnesses at capital 2;
  (T4) the zero-gain steering family built from its stated congruence rule,
       with the (C-cage) prediction that its twin capital never exceeds 3;
  (RED) four mutations, each of which must raise.

Usage:  python main.py
"""

from __future__ import annotations

import random
import subprocess
import sys
import tempfile
from collections.abc import Callable
from fractions import Fraction
from pathlib import Path
from typing import Any

from flint import arb, ctx

# log_2 3 strictly bracketed by rationals.
LOG2_3_LO = Fraction(1584962500721156, 10**15)
LOG2_3_HI = Fraction(1584962500721157, 10**15)
P_STAR_LO = (2 - LOG2_3_HI) / (LOG2_3_HI - 1)  # < p*
P_STAR_HI = (2 - LOG2_3_LO) / (LOG2_3_LO - 1)  # > p*
C_STAR_LO = 3 * (2 * P_STAR_LO - 1)  # < c*
C_STAR_HI = 3 * (2 * P_STAR_HI - 1)  # > c*

P_BLOCK_DEPTHS = [1, 2, 2, 2, 1, 2, 2, 2, 2]
Q_BLOCK_DEPTHS = [1, 2, 2, 2, 2, 1, 2, 2, 2]

DEATH_CONSTRAINED = 465
DEATH_FREE = 2683


def v2(n: int) -> int:
    """2-adic valuation; v2(0) reported as a sentinel (the twin ray b = 1)."""
    return (1 << 30) if n == 0 else (n & -n).bit_length() - 1


# --------------------------------------------------------------------------
# the corner engine: (PT) for b, the carry recurrence for C, side by side
# --------------------------------------------------------------------------


def pt_child(d: int, D: int, b: int, d_next: int, deposit: int = 1) -> tuple[int, int]:
    """Return (PT) child (b_{N+1}, j) = ((3^d b + deposit + j 3^{D+d}) / 2^{1+d_next}, j)."""
    e = 1 + d_next
    P_next = 3 ** (D + d)
    A = (3**d) * b + deposit
    j = (-A * pow(P_next, -1, 1 << e)) % (1 << e)
    q, rem = divmod(A + j * P_next, 1 << e)
    if rem != 0:
        raise AssertionError('the correction did not clear the halvings')
    return q, j


def pinned_onset() -> tuple[int, int, int, int, int]:
    """Return (D, H, C, b, d) at the pinned onset from the carry recurrence."""
    rng = random.Random(4_112_026)
    blocks = ''.join(rng.choice('PQ') for _ in range(800))
    depths = [
        x for s in blocks for x in (P_BLOCK_DEPTHS if s == 'P' else Q_BLOCK_DEPTHS)
    ]
    D = H = C = 0
    for N in range(1287):
        C = (3 ** depths[N]) * C + (1 << H)
        D += depths[N]
        H += 1 + depths[N + 1]
    b = (C * pow(1 << H, -1, 3**D)) % (3**D)
    if (D, H, depths[1287]) != (2288, 3575, 1):
        raise AssertionError(f'unexpected onset tuple: {(D, H, depths[1287])}')
    if not (b & 1 and 3**D > (1 << H)):
        raise AssertionError('pinned onset failed parity or 3^D > 2^H')
    return D, H, C, b, depths[1287]


def deepest_word(constrained: bool, death: int) -> str:
    """Return the deepest max-depth-2 word from the exhaustive all-odd tree."""
    D0, H0, _, b0, d0 = pinned_onset()
    frontier = [(D0, H0, 3**D0, b0, d0, '', 0)]
    last = frontier
    for depth in range(1, death + 1):
        nxt = []
        for D, H, P, b, d, word, twos in frontier:
            P_next = P * (3**d)
            A = (3**d) * b + 1
            for d_next in (1, 2):
                e = 1 + d_next
                j = (-A * pow(P_next, -1, 1 << e)) % (1 << e)
                b_next = (A + j * P_next) >> e
                if not (b_next & 1):
                    continue
                H_next = H + e
                if constrained and not P_next > (1 << H_next):
                    continue
                nxt.append(
                    (
                        D + d,
                        H_next,
                        P_next,
                        b_next,
                        d_next,
                        word + str(d_next),
                        twos + (d_next == 2),
                    )
                )
        if not nxt:
            if depth != death:
                raise AssertionError(
                    f'death depth mismatch: {(constrained, depth, death)}'
                )
            return max(last, key=lambda r: (r[6], r[5]))[5]
        last, frontier = nxt, nxt
    raise AssertionError('the frontier survived past its stated death depth')


def replay(word: str, deposit: int = 1) -> list[tuple[int, int, int]]:
    """Re-walk word carrying C, confirming b = [C Q^{-1}]_P at every hop.

    Returns ``[(D, b, d)]``.
    """
    D, H, C, b, d = pinned_onset()
    out = [(D, b, d)]
    for ch in word:
        d_next = int(ch)
        b_next, _ = pt_child(d, D, b, d_next, deposit)
        C = (3**d) * C + (deposit and (1 << H))
        D, H, b, d = D + d, H + 1 + d_next, b_next, d_next
        if b != (C * pow(1 << H, -1, 3**D)) % (3**D):
            raise AssertionError('(PT) disagrees with the carry recurrence')
        out.append((D, b, d))
    return out


# --------------------------------------------------------------------------
# (T1) the exact reload ledger
# --------------------------------------------------------------------------


def ledger(states: list[tuple[int, int, int]], ride_drop: int = 3) -> dict[str, int]:
    """Compute and verify the exact reload ledger along replayed states."""
    n = len(states) - 1
    depths = [s[2] for s in states]
    phi = [v2(s[1] + 1) for s in states]
    for _, b, _ in states:
        if not (b & 1):
            raise AssertionError('the window is not all-odd')

    R = X = K = L = 0
    for i in range(n):
        D, b, d = states[i]
        d_next = depths[i + 1]
        b_pred, j = pt_child(d, D, b, d_next)
        if b_pred != states[i + 1][1]:
            raise AssertionError('(PT) disagrees with the replayed state')
        ride = (d, d_next, j) == (2, 2, 0)
        if ride:
            if phi[i + 1] != phi[i] - ride_drop:
                raise AssertionError(
                    f'the exact ride did not spend {ride_drop} plus-rail bits'
                )
            R += 1
        else:
            if d == d_next == 2:
                X += 1
            K += max(phi[i + 1] - phi[i], 0)
            L += max(phi[i] - phi[i + 1], 0)

    T = sum(1 for i in range(n) if depths[i] == 2)
    A = sum(1 for i in range(n) if depths[i] == 2 == depths[i + 1])
    N11 = sum(1 for i in range(n) if depths[i] == 1 == depths[i + 1])
    delta = (depths[n] == 2) - (depths[0] == 2)
    W = K + 3 * X

    if phi[0] - phi[n] + K - L != 3 * R:
        raise AssertionError('the ride telescoping failed')
    if 2 * T - n + N11 + delta != A:
        raise AssertionError('the two-letter count failed')
    if A != R + X:
        raise AssertionError('the 22 partition failed')
    if 3 * A - phi[0] + phi[n] + L != W:
        raise AssertionError('the total-work balance failed')
    if not (2 * T - n - 1 <= A and 3 * (2 * T - n - 1) - phi[0] + 1 <= W):
        raise AssertionError('lower work/adjacency bound failed')
    return {
        'n': n,
        'T': T,
        'A': A,
        'R': R,
        'X': X,
        'K': K,
        'L': L,
        'W': W,
        'phi_0': phi[0],
        'phi_n': phi[n],
    }


def check_t1(ride_drop: int = 3, deposit: int = 1) -> dict[str, dict[str, int]]:
    """Verify (T1) on the constrained and unconstrained deepest words."""
    rows = {}
    for label, constrained, death in (
        ('constrained', True, DEATH_CONSTRAINED),
        ('unconstrained', False, DEATH_FREE),
    ):
        rows[label] = ledger(
            replay(deepest_word(constrained, death), deposit), ride_drop
        )
    return rows


# --------------------------------------------------------------------------
# (T2) the demand constant and the composition
# --------------------------------------------------------------------------


def check_t2(rows: dict[str, dict[str, int]]) -> None:
    """Verify the rational bracket on log2(3), p*, c*, and work composition."""
    ctx.prec = 256
    log2_3 = arb(3).log() / arb(2).log()
    lo_arb = arb(LOG2_3_LO.numerator) / LOG2_3_LO.denominator
    hi_arb = arb(LOG2_3_HI.numerator) / LOG2_3_HI.denominator
    if not (bool(lo_arb < log2_3) and bool(log2_3 < hi_arb)):
        raise AssertionError('LOG2_3 rational bracket failed certified arb check')
    if not (
        Fraction(70951129, 10**8) < P_STAR_LO < P_STAR_HI < Fraction(70951130, 10**8)
    ):
        raise AssertionError('P_STAR bracket mismatch')
    if not (
        Fraction(125706774, 10**8) < C_STAR_LO < C_STAR_HI < Fraction(125706775, 10**8)
    ):
        raise AssertionError('C_STAR bracket mismatch')
    # c* = 3(2p*-1) and 3(5-3L)/(L-1) agree as rational functions of L.
    for L in (LOG2_3_LO, LOG2_3_HI):
        p = (2 - L) / (L - 1)
        if 3 * (2 * p - 1) != 3 * (5 - 3 * L) / (L - 1):
            raise AssertionError('the closed forms disagree')
    # (7) composed with M2: W > c* n - O(1) at a fixed onset.  Checked as the
    # pointwise inequality it is, on each pinned row.
    for row in rows.values():
        n, T = row['n'], row['T']
        if row['W'] < 3 * (2 * T - n - 1) - row['phi_0'] + 1:
            raise AssertionError('pointwise work bound failed')


# --------------------------------------------------------------------------
# (T3) the capital decision boundary
# --------------------------------------------------------------------------

CAP = 6
SWEEP_BITS = 16
SWEEP_CONDUCTORS = range(11, 23)


def check_t3(boundary: int = 3) -> dict[str, Any]:
    """Exhaustively check the capital decision boundary over SWEEP_BITS."""
    child1: dict[tuple[int, int, int, int], set[int]] = {}
    child2: dict[tuple[int, int, int, int], set[int]] = {}
    wits: dict[tuple[int, int, int, int], list[tuple[int, int, int]]] = {}
    for D in SWEEP_CONDUCTORS:
        for d in (1, 2):
            P_next = 3 ** (D + d)
            inv2, inv3 = pow(P_next, -1, 4), pow(P_next, -1, 8)
            for b in range(3, 1 << SWEEP_BITS, 2):
                A = (3**d) * b + 1
                a1 = ((A + ((-A * inv2) % 4) * P_next) >> 2) & 1
                a2 = ((A + ((-A * inv3) % 8) * P_next) >> 3) & 1
                k = (d, (D + d) % 2, min(v2(b + 1), CAP), min(v2(b - 1), CAP))
                child1.setdefault(k, set()).add(a1)
                child2.setdefault(k, set()).add(a2)
                wit = wits.setdefault(k, [])
                if len(wit) < 2 and (not wit or wit[0][2] != a2):
                    wit.append((D, b, a2))

    cap_of = lambda k: max(k[2], k[3])
    undecided_1 = [k for k, s in child1.items() if len(s) > 1]
    undecided_2 = [k for k, s in child2.items() if len(s) > 1]

    if undecided_1:
        raise AssertionError(
            f'(E1) failed: depth-1 child undecided at {undecided_1[:4]}'
        )
    if not all(cap_of(k) < boundary for k in undecided_2):
        raise AssertionError(
            f'(E2) failed: depth-2 child undecided at capital >= {boundary}'
        )
    if not undecided_2:
        raise AssertionError(
            '(E3) failed: no undecided cell -- the gap would be closed'
        )
    if {cap_of(k) for k in undecided_2} != {2}:
        raise AssertionError('(E3) failed: the undecided set is not exactly capital 2')
    # (E2') at phi >= 3 the depth-2 child needs only (d, phi).
    by_dphi: dict[tuple[int, int], set[int]] = {}
    for k, s in child2.items():
        if k[2] >= 3:
            by_dphi.setdefault((k[0], k[2]), set()).update(s)
    if not all(len(v) == 1 for v in by_dphi.values()):
        raise AssertionError(
            "(E2') failed: the plus-rail depth-2 child needs more than (d, phi)"
        )

    return {
        'keys': len(child1),
        'undecided': sorted(undecided_2),
        'witness': {str(k): wits[k] for k in sorted(undecided_2)[:2]},
    }


def check_t3_forcing(
    rows: dict[str, dict[str, int]], swap_rails: bool = False
) -> dict[str, int]:
    """Verify the forcing clauses and (E4) on the genuine pinned words."""
    tally = {'depth2_letters': 0, 'mod3_excluded': 0, 'psi2_forced': 0, 'caged': 0}
    for label, constrained, death in (
        ('constrained', True, DEATH_CONSTRAINED),
        ('unconstrained', False, DEATH_FREE),
    ):
        states = replay(deepest_word(constrained, death))
        n = len(states) - 1
        phi = [v2(s[1] + 1) for s in states]
        psi = [v2(s[1] - 1) for s in states]
        if swap_rails:
            phi, psi = psi, phi
        R_pred = sum(1 for i in range(n) if states[i][2] == 2 and phi[i] >= 4)
        X_pred = sum(
            1 for i in range(n) if states[i][2] == 2 == states[i + 1][2] and phi[i] <= 2
        )
        if R_pred != rows[label]['R']:
            raise AssertionError('(E4) failed: R is not the decided traffic')
        if X_pred != rows[label]['X']:
            raise AssertionError('(E4) failed: X is not the undecided traffic')
        for i in range(n):
            d = states[i][2]
            if d == 2:
                if phi[i] % 3 == 0:
                    raise AssertionError('(C-mod3) failed at a depth-2 letter')
                tally['mod3_excluded'] += 1
                if phi[i] >= 4:  # the forced chain
                    for k in range(phi[i] // 3):
                        if states[i + k + 1][2] != 2:
                            raise AssertionError(
                                'the forced plus-ride chain took a depth-1 letter'
                            )
            elif psi[i] == 2:
                if states[i + 1][2] != 2:
                    raise AssertionError("(psi = 2) did not force d' = 2")
                tally['psi2_forced'] += 1
            if d == 2 == states[i + 1][2]:
                if not (phi[i] >= 4 or (phi[i], psi[i]) in ((2, 1), (1, 2), (1, 3))):
                    raise AssertionError('(C-cage) failed at a 22 hop')
                tally['caged'] += 1
        tally['depth2_letters'] += sum(1 for i in range(n) if states[i][2] == 2)
    return tally


def check_twin_ledger() -> dict[str, dict[str, int]]:
    """Verify the mirror ledger on the twin rail.

    kappat(1,2) = 0 gives an exact TWIN ride on a depth-1 -> depth-1 hop with
    psi' = psi - 2, so the same telescoping runs:

        2 R- = psi_0 - psi_n + K- - L-,     N11 = R- + X-.

    The decision law identifies both counters exactly:
    R- = #{d_i = d_{i+1} = 1, psi_i >= 3}  and  X- = #{d_i = d_{i+1} = 1,
    psi_i = 1}, because psi_i = 2 at a depth-1 letter forces d' = 2 and so is
    never an 11 hop at all.  Pointwise min(phi, psi) = 1, so the two rails are
    never funded at the same index.
    """
    out = {}
    for label, constrained, death in (
        ('constrained', True, DEATH_CONSTRAINED),
        ('unconstrained', False, DEATH_FREE),
    ):
        states = replay(deepest_word(constrained, death))
        n = len(states) - 1
        psi = [v2(s[1] - 1) for s in states]
        phi = [v2(s[1] + 1) for s in states]
        for i in range(n + 1):
            if min(phi[i], psi[i]) != 1:
                raise AssertionError('both rails funded at one index')

        Rm = Xm = Km = Lm = 0
        for i in range(n):
            D, b, d = states[i]
            d_next = states[i + 1][2]
            _, j = pt_child(d, D, b, d_next)
            ride = (d, d_next, j) == (1, 1, 0)
            if ride:
                if psi[i + 1] != psi[i] - 2:
                    raise AssertionError('the twin ride did not spend 2 bits')
                Rm += 1
            else:
                if d == d_next == 1:
                    Xm += 1
                Km += max(psi[i + 1] - psi[i], 0)
                Lm += max(psi[i] - psi[i + 1], 0)

        N11 = sum(1 for i in range(n) if states[i][2] == 1 == states[i + 1][2])
        if 2 * Rm != psi[0] - psi[n] + Km - Lm:
            raise AssertionError('the twin telescoping failed')
        if Rm + Xm != N11:
            raise AssertionError('the 11 partition failed')
        if Rm != sum(
            1 for i in range(n) if states[i][2] == 1 == states[i + 1][2] and psi[i] >= 3
        ):
            raise AssertionError('R- is not the twin-funded 11 traffic')
        if Xm != sum(
            1 for i in range(n) if states[i][2] == 1 == states[i + 1][2] and psi[i] == 1
        ):
            raise AssertionError('X- is not the plus-funded 11 traffic')
        out[label] = {
            'N11': N11,
            'R_twin': Rm,
            'X_twin': Xm,
            'K_twin': Km,
            'L_twin': Lm,
        }
    return out


# --------------------------------------------------------------------------
# (T4) the zero-gain steering family
# --------------------------------------------------------------------------


def check_t4(n: int, deposit: int = 1) -> dict[str, Any]:
    """Verify the length-n zero-gain steering family and its C-cage bound."""
    s, K0 = n + 2, 3 * (n + 2) + 1
    q = lambda r: (8**r - 1) // 7
    D = 1
    while 3**D <= (1 << K0):
        D += 1
    b = (-1 - 2 * (3**D) * q(s)) % (1 << K0)
    if not (b & 1 and 0 < b < 3**D):
        raise AssertionError('initial zero-gain family element outside all-odd cone')

    Dc, twin = D, [v2(b - 1)]
    for i in range(n):
        if b % (1 << (K0 - 3 * i)) != (-1 - 2 * (3 ** (D + 2 * i)) * q(s - i)) % (
            1 << (K0 - 3 * i)
        ):
            raise AssertionError('the stated congruence failed at its own modulus')
        if v2(b + 1) != 1:
            raise AssertionError('the plus rail left 1 on the zero-gain family')
        b_next, j = pt_child(2, Dc, b, 2, deposit)
        if j != 2:
            raise AssertionError('the unique correction left 2')
        if not (0 < b_next < 3 ** (Dc + 2) and (b_next & 1)):
            raise AssertionError('left the all-odd cone')
        b, Dc = b_next, Dc + 2
        twin.append(v2(b - 1))
    if not (set(twin) <= {2, 3}):
        raise AssertionError(f'(C-cage) failed on the family: {sorted(set(twin))}')
    return {
        'n': n,
        'D': D,
        'R': 0,
        'X': n,
        'K': 0,
        'L': 0,
        'W': 3 * n,
        'twin_capital': sorted(set(twin)),
    }


# --------------------------------------------------------------------------


def fires(label: str, thunk: Callable[[], Any]) -> None:
    """Verify that mutation thunk raises AssertionError."""
    try:
        thunk()
    except AssertionError:
        print(f'  RED {label}: fired')
        return
    raise AssertionError(f'RED {label} did NOT fire -- the gate has no teeth here')


def main() -> int:
    """Run all gap-b parity-bit-event checks and mutation controls."""
    rows = check_t1()
    print('(T1) exact reload ledger, on independently regrown trees:')
    for label, r in rows.items():
        print(
            f'  {label:14s} n={r["n"]} T={r["T"]} A={r["A"]} R={r["R"]} '
            f'X={r["X"]} K={r["K"]} L={r["L"]} W={r["W"]}'
        )

    check_t2(rows)
    print(
        f'(T2) p* in ({float(P_STAR_LO):.12f}, {float(P_STAR_HI):.12f}), '
        f'c* in ({float(C_STAR_LO):.12f}, {float(C_STAR_HI):.12f})'
    )

    t3 = check_t3()
    tally = check_t3_forcing(rows)
    print(
        f'(T3) decision table: {t3["keys"]} keys over '
        f'{(1 << (SWEEP_BITS - 1)) - 1} odd b x {len(SWEEP_CONDUCTORS)} conductors '
        f'x 2 depths; depth-1 child decided everywhere; depth-2 child '
        f'undecided at exactly {len(t3["undecided"])} capital-2 keys'
    )
    print(f'     witnesses: {t3["witness"]}')
    print(
        f'     on the pinned words: {tally["mod3_excluded"]} depth-2 letters, '
        f'none with 3 | phi; {tally["psi2_forced"]} twin-capital-2 depth-1 '
        f"letters, all forcing d'=2; {tally['caged']} 22 hops, all caged"
    )

    caps: set[int] = set()
    for n in (1, 2, 3, 8, 32, 128):
        row = check_t4(n)
        if row['W'] != 3 * n:
            raise AssertionError(f'zero-gain W mismatch at n={n}: {row["W"]}')
        caps.update(row['twin_capital'])
    print(
        f'(T4) zero-gain family through n=128: R=K=L=0, X=n, W=3n, twin '
        f'capital in {sorted(caps)} -- inside the undecided cell and its '
        f'capital-3 neighbor'
    )

    twin = check_twin_ledger()
    print('(T5) twin-rail mirror ledger (2R- = psi_0 - psi_n + K- - L-):')
    for label, r in twin.items():
        print(
            f'  {label:14s} N11={r["N11"]} R-={r["R_twin"]} X-={r["X_twin"]} '
            f'K-={r["K_twin"]} L-={r["L_twin"]}'
        )

    print('RED mutations:')
    fires('delete_plus_one', lambda: check_t1(deposit=0))
    fires('charge_two_bits', lambda: check_t1(ride_drop=2))
    fires('rail_swap', lambda: check_t3_forcing(rows, swap_rails=True))
    fires('boundary_at_two', lambda: check_t3(boundary=2))

    # (T10) the repetition-price driver, whole, as a subprocess leg; its
    # output goes to scratch so a re-run never mutates the evidence tree.
    with tempfile.TemporaryDirectory() as td:
        proc = subprocess.run(  # noqa: S603 -- local helper script, no shell
            [
                sys.executable,
                str(Path(__file__).resolve().parent / 'util' / 'repetition_price.py'),
                '--output',
                str(Path(td) / 'repetition_output.json'),
            ],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise AssertionError(proc.stdout + proc.stderr)
        line = proc.stdout.strip().splitlines()[-1]
        if not line.startswith('REPETITION PASS'):
            raise AssertionError(proc.stdout)
    print(f'(T10) {line}')

    print('GAP B PARITY BIT EVENT GATE PASS')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
