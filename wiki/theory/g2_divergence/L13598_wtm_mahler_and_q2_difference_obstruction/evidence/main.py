"""Exact integer and rational checks for L13598 (w_tm Mahler and Q^2-difference obstruction)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def thue_morse(n: int) -> int:
    """Return the Thue-Morse bit e_n = s_2(n) mod 2."""
    return n.bit_count() & 1


def compose_monomial(
    outer: tuple[int, int, int],
    inner: tuple[int, int, int],
) -> tuple[int, int, int]:
    """Compose two monomial maps (Q^a, Q^b z^d) as outer o inner."""
    a1, b1, d1 = inner
    a2, b2, d2 = outer
    return (a1 * a2, a1 * b2 + b1 * d2, d1 * d2)


def main() -> int:
    """Run exact integer and rational verification for L13598."""
    parser = evidence_parser(
        'Exact checks for L13598 (w_tm Mahler and Q^2-difference obstruction)'
    )
    args = parser.parse_args()
    n_deg = 64 if args.quick else 128
    h_max = 4 if args.quick else 5
    p_max = 50 if args.quick else 200
    checker = Checker()

    sign_ok = all(
        1 - 2 * thue_morse(n) == ((-1) ** thue_morse(n)) for n in range(n_deg)
    )
    checker.check(f'S = Theta - 2 F coefficient sign identity (n < {n_deg})', sign_ok)

    hfold_ok = True
    for h in range(1, 5):
        two_h = 1 << h
        four_h = 1 << (2 * h)
        reconstructed: dict[int, tuple[int, int]] = {}
        for r in range(two_h):
            sign_r = (-1) ** thue_morse(r)
            for m in range(n_deg):
                n = two_h * m + r
                if n >= n_deg:
                    break
                q_exp = r * r + four_h * m * m + (2 * two_h * r) * m
                coeff = sign_r * ((-1) ** thue_morse(m))
                if n in reconstructed:
                    hfold_ok = False
                reconstructed[n] = (q_exp, coeff)
        for n in range(n_deg):
            if reconstructed.get(n) != (n * n, (-1) ** thue_morse(n)):
                hfold_ok = False
    checker.check(
        f'exact h-fold decoupling identity for h = 1..4 (z-deg < {n_deg})', hfold_ok
    )

    t1 = (4, 0, 2)
    t2 = (4, 4, 2)
    t1_o_t2 = compose_monomial(t1, t2)
    t2_o_t1 = compose_monomial(t2, t1)
    noncomm_ok = t1_o_t2 == (16, 8, 4) and t2_o_t1 == (16, 16, 4) and t1_o_t2 != t2_o_t1
    for h in range(1, h_max + 1):
        seen: set[tuple[int, int, int]] = set()
        for mask in range(1 << h):
            cur = (1, 0, 1)
            for bit in range(h):
                cur = compose_monomial(t2 if ((mask >> bit) & 1) else t1, cur)
            seen.add(cur)
        expected = {(1 << (2 * h), (1 << (h + 1)) * r, 1 << h) for r in range(1 << h)}
        if seen != expected:
            noncomm_ok = False
    checker.check(
        f'non-commutation and {{T_1, T_2}}^h bijection for h = 1..{h_max}', noncomm_ok
    )

    # Exact identity Q z (S o T_2) = F - (F o T_1) - Q z (F o T_2) and (Q z sigma - 1)(Theta) = -1
    orbit_span_ok = True
    theta_elim_ok = True
    for n in range(n_deg):
        e_n = thue_morse(n)
        if n % 2 == 0:
            m = n // 2
            lhs_coeff = 0
            rhs_coeff = e_n - thue_morse(m)
            if lhs_coeff != rhs_coeff:
                orbit_span_ok = False
        else:
            m = (n - 1) // 2
            lhs_q = 1 + 4 * m * m + 4 * m
            lhs_coeff = (-1) ** thue_morse(m)
            rhs_coeff = e_n - thue_morse(m)
            # At odd n = 2m + 1, F - F o T_1 - Q z (F o T_2) has coefficient e_(2m+1) - e_m = (-1)^(e_m).
            if lhs_q != n * n or lhs_coeff != rhs_coeff:
                orbit_span_ok = False
        if n == 0:
            if 0 - 1 != -1:
                theta_elim_ok = False
        else:
            prev_q = (n - 1) * (n - 1) + 2 * (n - 1) + 1
            if prev_q != n * n:
                theta_elim_ok = False
    checker.check(
        f'Q z (S o T_2) = F - F o T_1 - Q z (F o T_2) (z-deg < {n_deg})', orbit_span_ok
    )
    checker.check(
        f'Theta elimination (Q z sigma - 1)(Theta) = -1 (z-deg < {n_deg})',
        theta_elim_ok,
    )

    q_val = Fraction(2, 3)
    big_q = q_val * q_val
    psi_ok = True
    for d in (4, 6, 8):
        z1 = 4 * (q_val ** (2 * d))
        z2 = 4 * (q_val ** (2 * d + 2))
        th1 = sum((big_q ** (n * n)) * (z1**n) for n in range(16))
        th2 = sum((big_q ** (n * n)) * (z2**n) for n in range(16))
        f2 = sum(thue_morse(n) * (big_q ** (n * n)) * (z2**n) for n in range(16))
        s2 = sum(
            ((-1) ** thue_morse(n)) * (big_q ** (n * n)) * (z2**n) for n in range(16)
        )
        psi_orig = (th1 - 1) / 2 + (q_val**d) * th2 + (q_val**d) * (q_val - 1) * f2
        psi_dec = (
            (th1 - 1) / 2
            + (q_val**d) * Fraction(q_val + 1, 2) * th2
            - (q_val**d) * Fraction(q_val - 1, 2) * s2
        )
        if psi_orig != psi_dec:
            psi_ok = False
        sig = 0
        for k in range(32):
            sig += d + k + thue_morse(k)
            if k % 2 == 1:
                n_idx = (k + 1) // 2
                if sig != 2 * n_idx * n_idx + 2 * d * n_idx:
                    psi_ok = False
            else:
                n_idx = k // 2
                if sig != 2 * n_idx * n_idx + (2 * d + 2) * n_idx + d + thue_morse(
                    n_idx
                ):
                    psi_ok = False
    checker.check('exact w_tm run-series Psi decoupling and sigma_k identities', psi_ok)

    inj_ok = True
    for h in range(1, h_max + 1):
        vals: set[int] = set()
        for j in range(11):
            for r in range(1 << h):
                v_val = (1 << h) * j - r
                if v_val in vals:
                    inj_ok = False
                vals.add(v_val)
    checker.check(
        f'injectivity of (r, j) -> 2^h j - r for h = 1..{h_max}, j = 0..10', inj_ok
    )

    tm = [thue_morse(i) for i in range(4 * p_max + 1200)]
    aper_ok = True
    for period in range(1, p_max + 1):
        if not any(tm[i] != tm[i + period] for i in range(1000, 1000 + 2 * period)):
            aper_ok = False
    checker.check(f'Thue-Morse non-periodicity for all P = 1..{p_max}', aper_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
