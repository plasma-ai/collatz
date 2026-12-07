"""Evidence for L13603: Local Carry-Restart and piecewise-periodic s-block floors."""

from __future__ import annotations

from fractions import Fraction

import flint

from tools import Checker, evidence_parser

flint.ctx.prec = 256

ALPHA_HI = Fraction(485, 306)
DELTA_HI = ALPHA_HI - 1
BP_OVER_P = Fraction(11, 10000)


def arb_log2(value: int) -> flint.arb:
    """Return log_2(value) as a 256-bit arb enclosure."""
    return flint.arb(value).log() / flint.arb(2).log()


def arb_delta() -> flint.arb:
    """Return delta = log_2(3) - 1 as a 256-bit arb enclosure."""
    return flint.arb(3).log() / flint.arb(2).log() - flint.arb(1)


def block_coeffs(r: int) -> tuple[Fraction, Fraction, Fraction]:
    """Return certified (c_1(r), c_0(r), C_B(r)) from L13602(c)."""
    x = Fraction(1, r - 1)
    denom_wge = 1 - ALPHA_HI * x - DELTA_HI * (x**2)
    c0_wlt = 1 + ALPHA_HI * r / (r - 1 - ALPHA_HI)
    c1_wlt = 1 + ALPHA_HI + (ALPHA_HI**2) * r / (r - 1 - ALPHA_HI)
    c_l0_b = Fraction(2) / (1 - 2 * ALPHA_HI * x)
    c0 = max((1 + x) / denom_wge, c0_wlt)
    c1 = max((1 + ALPHA_HI) / denom_wge, c1_wlt, Fraction(1) / (1 - 2 * ALPHA_HI * x))
    c_b = max(Fraction(1) / denom_wge, c0_wlt, c_l0_b)
    return c1, c0, c_b


def check_local_carry_restart(chk: Checker, quick: bool) -> None:
    """Check Clause (a): synthetic carry-restart identity, cone preservation, and L_0 kill."""
    chk.check('rational bracket 3^306 < 2^485', 3**306 < (1 << 485))

    rs = [5, 17] if quick else [5, 6, 10, 17, 100]
    for r in rs:
        l0_lhs = 2 * ALPHA_HI / (r - 1) + 2 * BP_OVER_P
        chk.check(f"A'=s'=0 L_0 kill at r={r} (< 1)", l0_lhs < 1)

    # Exact synthetic integer candidate checking carry recurrence and Local Carry-Restart.
    p_mod = 120
    a_vals = [0, 12, 24, 36, 48]
    u_vals = [0, 3, 9, 15, 21]
    w_vals = [0] + [a_vals[i] + u_vals[i] for i in range(1, 5)]
    c_vals = [0, 5, 7, 11, 13]
    mod_val = 1 << p_mod
    s_mod = (
        sum(
            (c_vals[i] * (1 << w_vals[i]) * pow(3, -a_vals[i], mod_val)) % mod_val
            for i in range(1, 5)
        )
        % mod_val
    )
    z_int = (-s_mod) % mod_val
    chk.check('synthetic Z > 0', z_int > 0)

    sigmas: list[Fraction] = [Fraction(z_int)]
    for i in range(1, 5):
        sigmas.append(
            sigmas[-1] + Fraction(c_vals[i] * (1 << w_vals[i]), 3 ** a_vals[i])
        )
    chk.check('synthetic congruence mod 2^P', sigmas[4].numerator % (1 << p_mod) == 0)

    carries: list[Fraction] = [Fraction(z_int, 1 << w_vals[1])]
    for i in range(1, 4):
        carries.append(Fraction(3 ** a_vals[i], 1 << w_vals[i + 1]) * sigmas[i])

    carries_ok = all(
        h_val.denominator == 1 and h_val.numerator > 0 for h_val in carries
    )
    chk.check('all synthetic carries H_0..H_3 are positive integers', carries_ok)

    recurrence_ok = all(
        3 ** (a_vals[i] - a_vals[i - 1]) * carries[i - 1] + c_vals[i]
        == (1 << (w_vals[i + 1] - w_vals[i])) * carries[i]
        for i in range(1, 4)
    )
    chk.check('exact carry recurrence holds for i=1..3', recurrence_ok)

    # Local Carry-Restart at i_0 = 3.
    tilde_z = 3 ** (a_vals[3] - a_vals[2]) * carries[2]
    chk.check(
        'tilde Z equals 3^(A_3) Sigma_2 / 2^(W_3)',
        tilde_z == Fraction(3 ** a_vals[3], 1 << w_vals[3]) * sigmas[2],
    )
    chk.check(
        'tilde Z is a positive integer',
        tilde_z.denominator == 1 and tilde_z.numerator > 0,
    )
    shifted_sum = tilde_z + sum(
        Fraction(
            c_vals[i] * (1 << (w_vals[i] - w_vals[3])),
            3 ** (a_vals[i] - a_vals[3]),
        )
        for i in range(3, 5)
    )
    chk.check(
        'shifted sum equals (3^(A_3)/2^(W_3)) Sigma_4',
        shifted_sum == Fraction(3 ** a_vals[3], 1 << w_vals[3]) * sigmas[4],
    )
    chk.check(
        'shifted congruence holds mod 2^(P - W_3)',
        shifted_sum.numerator % (1 << (p_mod - w_vals[3])) == 0,
    )
    lhs_cone = arb_log2(tilde_z.numerator)
    rhs_cone = (
        arb_log2(z_int) + arb_delta() * flint.arb(a_vals[3]) - flint.arb(u_vals[3])
    )
    chk.check(
        "automatic cone preservation log_2(tilde Z) >= z + delta A_3 - d' u_3",
        bool(lhs_cone > rhs_cone),
    )


def check_piecewise_s_block(chk: Checker, quick: bool) -> None:
    """Check Clause (b): exact recursive vs closed-form s-block floors."""
    s_list = [2, 3] if quick else [2, 3, 4]
    for r_min in (5, 17):
        c1, c0, c_b = block_coeffs(r_min)
        lam = 1 + c0 * DELTA_HI
        for s_cnt in s_list:
            a_z, a_b = c1, c_b
            for _ in range(s_cnt - 1):
                a_z = lam * a_z + c0
                a_b = lam * a_b + (c0 + c_b)
            a_z_closed = (lam ** (s_cnt - 1)) * c1 + (lam ** (s_cnt - 1) - 1) / DELTA_HI
            a_b_closed = (lam ** (s_cnt - 1)) * c_b + (
                (lam ** (s_cnt - 1) - 1) / (c0 * DELTA_HI)
            ) * (c0 + c_b)
            chk.check(
                f'r_min={r_min}, s={s_cnt}: recurrence matches closed form',
                a_z == a_z_closed and a_b == a_b_closed,
            )
            h_gen = (1 - a_b * BP_OVER_P) / a_z
            a_z_crit = c1 + (s_cnt - 1) * c0
            a_b_crit = c_b + (s_cnt - 1) * (c0 + c_b)
            h_crit = (1 - a_b_crit * BP_OVER_P) / a_z_crit

            if r_min == 5 and s_cnt == 2:
                chk.check(
                    'r_min=5, s=2 general z/P > 0.0300', h_gen > Fraction(300, 10000)
                )
            if r_min == 17 and s_cnt == 2:
                chk.check(
                    'r_min=17, s=2 general z/P > 0.0555', h_gen > Fraction(555, 10000)
                )
                chk.check(
                    'r_min=17, s=2 critical z/P > 0.1176',
                    h_crit > Fraction(1176, 10000),
                )
            if r_min == 17 and s_cnt == 3:
                chk.check(
                    'r_min=17, s=3 critical z/P > 0.0872', h_crit > Fraction(872, 10000)
                )
            if r_min == 17 and s_cnt == 4:
                chk.check(
                    'r_min=17, s=4 critical z/P > 0.0690', h_crit > Fraction(690, 10000)
                )


def main() -> int:
    """Run all L13603 verification checks."""
    args = evidence_parser(
        'L13603 Local Carry-Restart and piecewise-periodic floors'
    ).parse_args()
    chk = Checker()
    check_local_carry_restart(chk, args.quick)
    check_piecewise_s_block(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
