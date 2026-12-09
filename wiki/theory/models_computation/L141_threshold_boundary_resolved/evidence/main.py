"""Machine evidence for L141 (threshold boundary resolved).

What this checks (see the claim page and _proof.md). The (c-finite)
decision is by theorem (absorption lemma + L138 localization + L139
Corollary S); what L141 adds beyond the consumed chain is (i) the
restated descent-certificate identity and (ii) the absorption
bookkeeping, plus the DC1 sign layer. The legs exercise exactly
those:

1. Certificate identity (D side, 3n+1): for ALL parity words p with
   1 <= |p| = j <= 10, build (s_p, a_p, rho_p) by the affine
   recurrence (odd bits: a -> a + 1, rho -> 3 rho + 2^t; class bit
   chosen so the trajectory parity matches p) and verify on the
   first 50 class members n = s_p + k 2^j (n >= 1): the trajectory
   follows parities p exactly and T^j(n) = (3^{a_p} n + rho_p)/2^j
   with exact divisibility; rho_p >= 0 throughout.
2. Threshold equivalence: for every VALID word (3^{a_p} < 2^j,
   d_p = 2^j - 3^{a_p}, N_p = rho_p // d_p + 1), T^j(n) < n iff
   n >= N_p — both directions, with instances on both sides of N_p
   whenever the class has members below N_p.
3. Absorption bookkeeping: a concrete finite threshold form (M = 64;
   bank polynomials alpha_r x^{d_r} + c_r with alpha_r = (r mod 5)
   + 1, d_r = (r mod 2) + 1, c_r = 3 r + 1; global thresholds
   100/1000/5000 adding indicator shifts 7/11/13) evaluated
   piecewise equals the reduction's per-residue polynomials mod 64
   (indicators frozen at 1) for all n in [N0, 20000], N0 = 5001.
4. DC1 sign layer, thresholds: the 3n-1 recurrence (odd bits:
   rho -> 3 rho - 2^t) gives rho'_p <= 0 for ALL words to j = 10 —
   every valid D' class certifies descent from N'_p = 1.
5. DC1 sign layer, coverage: the T' cycle (5 7 10) never dips below
   5 along its period, and every parity-word prefix read from the
   cycle minimum 5 to j = 60 is INVALID (exact test 3^a >= 2^j) —
   the cycle minimum escapes every valid certificate, so no
   certificate covers D' (phases 7 and 10 dip and are separately
   matched by short certificates; the failure at the minimum is
   what suffices).
6. Mutation probe: on the 3n+1 side thresholds are genuinely
   non-vacuous — valid words with N_p > 1 exist (the sign contrast
   with leg 4 is real, not an artifact of the recurrence).
7. Mutation probe: perturbing rho_p to rho_p + 1 breaks the
   identity (divisibility or value) on every sampled valid word —
   a wrong recurrence is caught.
8. Mutation probe: the absorption freeze fails below N0 — the
   frozen-shift formula disagrees with the piecewise form at some
   n < N0 — so "eventually" is load-bearing, not decoration.

Exact integer arithmetic throughout; no floats. Quick mode runs the
same legs at reduced ranges (j <= 8, 20 members, bookkeeping to
8000, prefixes to j = 30). Measured runtime: quick about 0.1 s,
full about 0.2 s.
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser


def t_shortcut(n: Any) -> Any:
    """Compute t shortcut."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def t_prime(n: Any) -> Any:
    """Compute t prime."""
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2


def word_data(p: Any, sign: Any) -> Any:
    """(s, a, rho) for parity word p on the (3n + sign)/2 shortcut: T^j(n) = (3^a n + rho) / 2^j for n == s (mod 2^j), trajectory parities following p."""
    s, a, rho = 0, 0, 0
    for t, bit in enumerate(p):
        num = 3**a * s + rho
        if not (num % (2**t) == 0):
            raise AssertionError('check failed: num % (2 ** t) == 0')
        if (num // (2**t)) % 2 != bit:
            s += 2**t
        if bit == 1:
            a, rho = a + 1, 3 * rho + sign * 2**t
    return s, a, rho


def words(jmax: Any) -> Any:
    """Compute words."""
    for j in range(1, jmax + 1):
        for code in range(2**j):
            yield j, [(code >> t) & 1 for t in range(j)]


def check_identity(jmax: Any, members: Any) -> Any:
    """Legs 1 and 2: identity + threshold equivalence.

    Returns (identity_ok, threshold_ok, n_words, n_valid, n_below).
    """
    n_words = n_valid = n_below = 0
    for j, p in words(jmax):
        s, a, rho = word_data(p, +1)
        n_words += 1
        if rho < 0:
            return False, False, n_words, n_valid, n_below
        valid = 3**a < 2**j
        d = 2**j - 3**a
        cap = rho // d + 1 if valid else 0
        below = above = 0
        for k in range(members):
            n = s + k * 2**j
            if n < 1:
                continue
            m, traj = n, []
            for _ in range(j):
                traj.append(m % 2)
                m = t_shortcut(m)
            if (
                traj != p
                or (3**a * n + rho) % 2**j != 0
                or m != (3**a * n + rho) // 2**j
            ):
                return False, False, n_words, n_valid, n_below
            if valid:
                if (m < n) != (n >= cap):
                    return True, False, n_words, n_valid, n_below
                if n >= cap:
                    above += 1
                else:
                    below += 1
        if valid:
            n_valid += 1
            if above == 0:
                return True, False, n_words, n_valid, n_below
            # classes with members below N_p must witness the
            # converse direction too
            if s >= 1 and cap > s:
                if below == 0:
                    return True, False, n_words, n_valid, n_below
                n_below += 1
    return True, True, n_words, n_valid, n_below


# The concrete finite threshold form of leg 3: M = 64, three global
# thresholds with indicator shift terms.
ABSORB_M = 64
THRESHOLDS = [(100, 7), (1000, 11), (5000, 13)]
ABSORB_N0 = 5001


def bank_poly(r: Any, x: Any) -> Any:
    """Compute bank poly."""
    alpha, deg, c = (r % 5) + 1, (r % 2) + 1, 3 * r + 1
    return alpha * x**deg + c


def threshold_form(n: Any) -> Any:
    """Compute threshold form."""
    val = bank_poly(n % ABSORB_M, n)
    for cut, shift in THRESHOLDS:
        if n >= cut:
            val += shift
    return val


def check_absorption(nmax: Any) -> Any:
    """Check absorption."""
    shift = sum(s for _, s in THRESHOLDS)  # indicators frozen at 1
    return all(
        threshold_form(n) == bank_poly(n % ABSORB_M, n) + shift
        for n in range(ABSORB_N0, nmax + 1)
    )


def check_rho_prime(jmax: Any) -> Any:
    """Check rho prime."""
    return all(word_data(p, -1)[2] <= 0 for _, p in words(jmax))


def check_dprime_cycle(jmax: Any) -> Any:
    """Check dprime cycle."""
    orbit, m = [], 5
    for _ in range(3):
        orbit.append(m)
        m = t_prime(m)
    if m != 5 or orbit != [5, 7, 10] or min(orbit) != 5:
        return False
    m, a = 5, 0
    for j in range(1, jmax + 1):
        a += m % 2
        m = t_prime(m)
        if 3**a < 2**j:  # a valid prefix would cover the cycle
            return False
    return True


def count_nonvacuous(jmax: Any) -> Any:
    """Leg 6: valid 3n+1 words with N_p > 1."""
    hits = 0
    for j, p in words(jmax):
        _, a, rho = word_data(p, +1)
        if 3**a < 2**j and rho // (2**j - 3**a) + 1 > 1:
            hits += 1
    return hits


def check_rho_mutation(jmax: Any, members: Any) -> Any:
    """Leg 7: rho + 1 breaks the identity on every sampled valid word (divisibility or value fails for some class member)."""
    for j, p in words(jmax):
        s, a, rho = word_data(p, +1)
        if 3**a >= 2**j:
            continue
        broken = False
        for k in range(members):
            n = s + k * 2**j
            if n < 1:
                continue
            m = n
            for _ in range(j):
                m = t_shortcut(m)
            if (3**a * n + rho + 1) % 2**j != 0 or m != (3**a * n + rho + 1) // 2**j:
                broken = True
                break
        if not broken:
            return False
    return True


def check_freeze_fails_below() -> Any:
    """Leg 8: the frozen-shift formula is wrong somewhere below N0."""
    shift = sum(s for _, s in THRESHOLDS)
    return any(
        threshold_form(n) != bank_poly(n % ABSORB_M, n) + shift
        for n in range(1, ABSORB_N0)
    )


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify the machine layer of L141 (threshold boundary '
        'resolved): the descent-certificate identity and threshold '
        'equivalence, the absorption bookkeeping, the DC1 sign '
        "layer (rho' <= 0; the uncovered D' cycle), and mutation "
        'probes for each.'
    ).parse_args()
    quick = arguments.quick
    jmax = 8 if quick else 10
    members = 20 if quick else 50
    absorb_nmax = 8000 if quick else 20000
    prefix_jmax = 30 if quick else 60

    checker = Checker()

    ok_id, ok_thr, n_words, n_valid, n_below = check_identity(jmax, members)
    checker.check(
        f'certificate identity: all {n_words} parity words to '
        f'j = {jmax}, {members} class members each, exact affine '
        'composition with rho_p >= 0',
        ok_id and n_words == 2 ** (jmax + 1) - 2,
    )
    checker.check(
        f'threshold equivalence: T^j(n) < n iff n >= N_p on all '
        f'{n_valid} valid words, both directions ({n_below} classes '
        'witnessing members below N_p)',
        ok_thr and n_valid > 0 and n_below > 0,
    )

    checker.check(
        f'absorption bookkeeping: the M = {ABSORB_M} threshold form '
        f'equals its per-residue reduction on [{ABSORB_N0}, '
        f'{absorb_nmax}]',
        check_absorption(absorb_nmax),
    )

    checker.check(
        f"DC1 thresholds: rho'_p <= 0 for all parity words to "
        f"j = {jmax} on the 3n-1 recurrence (D' thresholds "
        'vacuous)',
        check_rho_prime(jmax),
    )

    checker.check(
        f"DC1 coverage: the T' cycle (5 7 10) is dipless and every "
        f'parity prefix read from the cycle minimum 5 to '
        f'j = {prefix_jmax} is invalid (3^a >= 2^j exactly)',
        check_dprime_cycle(prefix_jmax),
    )

    nonvac = count_nonvacuous(jmax)
    checker.check(
        f'mutation probe: 3n+1 thresholds genuinely non-vacuous '
        f'({nonvac} valid words with N_p > 1 to j = {jmax} — the '
        'sign contrast is real)',
        nonvac > 0,
    )

    checker.check(
        f'mutation probe: rho_p + 1 breaks the identity on every '
        f'valid word to j = {jmax}',
        check_rho_mutation(jmax, members),
    )

    checker.check(
        'mutation probe: the frozen-shift formula fails below N0 '
        '(the absorption threshold is load-bearing)',
        check_freeze_fails_below(),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
