"""Evidence for L13604: carry-ratio floor, monotone independence, and telescoped identity."""

from __future__ import annotations

import random
from fractions import Fraction

import flint
import sympy as sp

from tools import Checker, evidence_parser

flint.ctx.prec = 256

ALPHA_HI = Fraction(485, 306)
DELTA_HI = ALPHA_HI - 1


def check_carry_ratio_and_monotone_independence(chk: Checker) -> None:
    """Check Clause (a) L591(A.4) constant and Clause (b) L328 monotone threshold."""
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    exp1 = flint.arb(1).exp()

    # Step 1 (u != v) L328 threshold at d = 5000.
    lhs_uv = (
        flint.arb(720)
        * (flint.arb(4 * 5000 * 5000) ** (flint.arb(133) / flint.arb(10)))
        * flint.arb(5001)
    )
    rhs_uv = flint.arb(2) ** flint.arb(4500)
    chk.check(
        'L328 u != v threshold at d=5000 (< 2^376 < 2^4500)',
        bool(lhs_uv < (flint.arb(2) ** 376) and lhs_uv < rhs_uv),
    )

    # Step 3 L591(A.4) constant < 2^43.
    chk.check('4 e < 12', bool(flint.arb(4) * exp1 < flint.arb(12)))
    lhs_log_lam = (flint.arb(9) / flint.arb(10)) * ln2 * flint.arb(5000) - flint.arb(
        10002
    ).log()
    chk.check(
        '-ln|Lambda| > 0.62 * 5000 at d=5000',
        bool(lhs_log_lam > flint.arb(62) / flint.arb(100) * flint.arb(5000)),
    )

    k3 = (
        (flint.arb(7) / flint.arb(5))
        * (flint.arb(30) ** 6)
        * (flint.arb(3) ** (flint.arb(9) / flint.arb(2)))
    )
    c_a = flint.arb(24) * k3
    c_carry_denom = c_a * ln3 * (ln2**3) / (flint.arb(62) / flint.arb(100))
    chk.check(
        'L591(A.4) carry-ratio denominator constant < 2^43',
        bool(c_carry_denom < (flint.arb(2) ** 43)),
    )

    # Clause (b): K <= 2^(d/20) monotone zero-sum independence via L328 alone.
    k_max = flint.arb(2) ** flint.arb(250)
    r_max = flint.arb(4) * k_max * flint.arb(5000 * 5000)
    err_ub = k_max * flint.arb(5001) * (flint.arb(2) ** flint.arb(-4500))
    l328_lb = flint.arb(1) / (
        flint.arb(720) * (r_max ** (flint.arb(133) / flint.arb(10)))
    )
    chk.check(
        'Clause (b) at d=5000, K=2^250: Bernoulli error < L328 lower bound',
        bool(err_ub < l328_lb),
    )

    g_5000 = (
        (flint.arb(37) / flint.arb(200)) * flint.arb(5000)
        - (flint.arb(133) / flint.arb(10)) * (flint.arb(4 * 5000 * 5000).log() / ln2)
        - (flint.arb(720 * 5001).log() / ln2)
    )
    g_prime_5000 = (
        flint.arb(37) / flint.arb(200)
        - (flint.arb(266) / flint.arb(10)) / (flint.arb(5000) * ln2)
        - flint.arb(1) / (flint.arb(5001) * ln2)
    )
    chk.check('Clause (b) g(5000) > 549', bool(g_5000 > flint.arb(549)))
    chk.check(
        "Clause (b) g'(5000) > 0.177",
        bool(g_prime_5000 > flint.arb(177) / flint.arb(1000)),
    )


def check_telescoped_orbits_and_rational_barrier(chk: Checker) -> None:
    """Check Clause (c.1) on 6 Collatz orbits and Clause (c.2) periodic rational barrier."""
    ln2 = flint.arb(2).log()
    chk.check(
        'log_2(144) < 7.5',
        bool(flint.arb(144).log() / ln2 < flint.arb(15) / flint.arb(2)),
    )
    chk.check(
        'alpha_+ * 2^(-19) / 100 < 10^(-6)',
        ALPHA_HI * Fraction(1, 100 * (1 << 19)) < Fraction(1, 10**6),
    )

    all_orbits_ok = True
    for n_orb in (27, 31, 63, 127, 255, 703):
        n_steps = 80
        cur = n_orb
        gaps: list[tuple[int, int, int]] = []
        o_cnt = 0
        e_cnt = 0
        in_gap = False
        g_start_o = 0
        g_start_e = 0
        for _ in range(n_steps):
            if cur % 2 == 0:
                if not in_gap:
                    in_gap = True
                    g_start_o = o_cnt
                    g_start_e = e_cnt
                e_cnt += 1
                cur //= 2
            else:
                if in_gap:
                    gaps.append((g_start_o, g_start_e, e_cnt))
                    in_gap = False
                o_cnt += 1
                cur = (3 * cur + 1) // 2
        if in_gap:
            gaps.append((g_start_o, g_start_e, e_cnt))

        m_grid = 10
        d_grid = n_steps // m_grid
        ls = [round(Fraction(o, d_grid)) for o, _, _ in gaps]
        us = [0] + [round(Fraction(e1, d_grid)) for _, _, e1 in gaps]
        rs = [o - d_grid * lv for (o, _, _), lv in zip(gaps, ls, strict=True)]
        ss = [0] + [
            e1 - d_grid * uv for (_, _, e1), uv in zip(gaps, us[1:], strict=True)
        ]
        r_rem = max((abs(x) for x in rs + ss), default=0)
        b_scale = 12**r_rem
        z_scale = b_scale * (n_orb + 1)
        u_base = Fraction(1 << d_grid)
        v_base = Fraction(1, 3**d_grid)
        lhs_val = Fraction(z_scale)
        for idx, (o_val, _, e1_val) in enumerate(gaps):
            lv = ls[idx]
            uv = us[idx + 1]
            u_prev = us[idx]
            rv = rs[idx]
            sv = ss[idx + 1]
            s_prev = ss[idx]
            c_plus = (1 << (2 * r_rem + rv + sv)) * (3 ** (r_rem - rv))
            c_minus = (1 << (2 * r_rem + rv + s_prev)) * (3 ** (r_rem - rv))
            if not (1 <= c_plus <= 144**r_rem and 1 <= c_minus <= 144**r_rem):
                all_orbits_ok = False
            lhs_val += c_plus * (u_base ** (lv + uv)) * (v_base**lv) - c_minus * (
                u_base ** (lv + u_prev)
            ) * (v_base**lv)
            if Fraction(e1_val) > DELTA_HI * o_val + n_orb.bit_length() + (idx + 1):
                all_orbits_ok = False
        rhs_val = Fraction(b_scale * (1 << n_steps) * (cur + 1), 3**o_cnt)
        if lhs_val != rhs_val or lhs_val.numerator % (1 << (d_grid * m_grid)) != 0:
            all_orbits_ok = False
    chk.check(
        'Clause (c.1) exact telescoped identity & cone bound on 6 Collatz orbits',
        all_orbits_ok,
    )

    # Clause (c.2) periodic rational barrier.
    barrier_ok = True
    for r_rep in (2, 4, 8):
        k_per = 40
        g_per = 1
        while (1 << (k_per + g_per)) <= 3**k_per:
            g_per += 1
        p_per = k_per + g_per
        den = (1 << p_per) - 3**k_per
        num = (1 << k_per) * ((1 << g_per) - 1)
        if den <= 0:
            barrier_ok = False
            continue
        z_rat = Fraction(num, den)
        s_rat = sum(
            Fraction((1 << (g * p_per)) - (1 << (g * p_per - g_per)), 3 ** (g * k_per))
            for g in range(1, r_rep + 1)
        )
        if z_rat + s_rat != z_rat * Fraction(
            1 << (r_rep * p_per), 3 ** (r_rep * k_per)
        ):
            barrier_ok = False
        h_rat = Fraction(max(num.bit_length(), den.bit_length()), r_rep * p_per)
        if abs(h_rat - Fraction(1, r_rep)) >= Fraction(1, 20):
            barrier_ok = False
    chk.check(
        'Clause (c.2) periodic rational barrier identity and height ~ 1/r', barrier_ok
    )


def check_exploratory_lll(chk: Checker, quick: bool) -> None:
    """Run exploratory small-r Stanley 3-AP-free LLL sanity check and planted positive control."""
    ln2 = flint.arb(2).log()
    stanley = [
        x
        for x in range(1, 200)
        if all(dig in (0, 1) for dig in sp.ntheory.digits(x, 3)[1:])
    ]
    s_set = set(stanley)
    ap_free = all(
        (2 * stanley[j] - stanley[i]) not in s_set
        for i in range(len(stanley))
        for j in range(i + 1, len(stanley))
    )
    chk.check('Stanley set in [1, 200] is strictly 3-AP-free', ap_free)

    m_bits = 260
    mod_val = 1 << m_bits
    scale_s = 1 << ((30 * m_bits) // 100)
    rng = random.Random(2026)
    trials_per_r = 4 if quick else 25
    pool = [x for x in stanley if 10 <= x <= 150]
    height_floor = flint.arb(3869) / 10000
    w_cap = flint.arb(1) / 10
    low_height_ok = True
    congruences_ok = True
    for r_cnt in (3, 4, 5):
        for _ in range(trials_per_r):
            os_list = sorted(rng.sample(pool, r_cnt))
            es_list: list[int] = []
            prev_e = 0
            valid = True
            for o_val in os_list:
                e_delta = (3**o_val).bit_length() - 1 - o_val
                e_hi = min(e_delta, m_bits - o_val - 1)
                if e_hi <= prev_e:
                    valid = False
                    break
                e_val = rng.randint(max(prev_e + 1, (3 * e_hi) // 4), e_hi)
                es_list.append(e_val)
                prev_e = e_val
            if not valid:
                continue
            t_list: list[int] = []
            e_prev = 0
            for o_val, e_val in zip(os_list, es_list, strict=True):
                inv3 = pow(3, -o_val, mod_val)
                t_list.append(
                    (inv3 * ((1 << (o_val + e_val)) - (1 << (o_val + e_prev))))
                    % mod_val
                )
                e_prev = e_val
            basis = [[0] * (r_cnt + 1) for _ in range(r_cnt + 1)]
            basis[0][0] = mod_val
            for g in range(r_cnt):
                basis[g + 1][0] = t_list[g]
                basis[g + 1][g + 1] = scale_s
            reduced = sp.Matrix(basis).lll()
            for row_i in range(r_cnt + 1):
                v0 = int(reduced[row_i, 0])
                cs = [int(reduced[row_i, g + 1]) // scale_s for g in range(r_cnt)]
                z_val = -v0
                if z_val == 0 or any(c == 0 for c in cs):
                    continue
                if z_val < 0:
                    z_val = -z_val
                    cs = [-c for c in cs]
                if (
                    z_val + sum(c * tv for c, tv in zip(cs, t_list, strict=True))
                ) % mod_val != 0:
                    congruences_ok = False
                w_eff = flint.arb(max(abs(c) for c in cs) + 1).log() / (ln2 * m_bits)
                h_eff = flint.arb(z_val + 1).log() / (ln2 * m_bits)
                if not bool(w_eff > w_cap) and not bool(h_eff >= height_floor):
                    low_height_ok = False
    chk.check(
        'Stanley small-r LLL sanity check: congruences valid & zero low-height hits',
        congruences_ok and low_height_ok,
    )

    # Planted-witness positive control.
    m_pos = 200
    mod_pos = 1 << m_pos
    r_pos = 4
    scale_pos = 1 << (m_pos // 4)
    os_p = [27, 45, 81, 108]
    es_p = [12, 22, 40, 56]
    t_pos: list[int] = []
    e_prev = 0
    for o_val, e_val in zip(os_p, es_p, strict=True):
        t_pos.append(
            (
                pow(3, -o_val, mod_pos)
                * ((1 << (o_val + e_val)) - (1 << (o_val + e_prev)))
            )
            % mod_pos
        )
        e_prev = e_val
    c_plant = [31, 47, 59, 73]
    z_plant = (1 << 58) + 12345
    rem_p = (
        z_plant + sum(c * tv for c, tv in zip(c_plant, t_pos, strict=True))
    ) % mod_pos
    t_pos[0] = (t_pos[0] - rem_p * pow(c_plant[0], -1, mod_pos)) % mod_pos
    basis_p = [[0] * (r_pos + 1) for _ in range(r_pos + 1)]
    basis_p[0][0] = mod_pos
    for g in range(r_pos):
        basis_p[g + 1][0] = t_pos[g]
        basis_p[g + 1][g + 1] = scale_pos
    reduced_p = sp.Matrix(basis_p).lll()
    recovered = False
    for row_i in range(r_pos + 1):
        v0 = int(reduced_p[row_i, 0])
        cs = [int(reduced_p[row_i, g + 1]) // scale_pos for g in range(r_pos)]
        z_r = -v0
        if z_r == 0 or any(c == 0 for c in cs):
            continue
        if z_r < 0:
            z_r = -z_r
            cs = [-c for c in cs]
        w_r = flint.arb(max(abs(c) for c in cs) + 1).log() / (ln2 * m_pos)
        h_r = flint.arb(z_r + 1).log() / (ln2 * m_pos)
        if (
            bool(w_r <= flint.arb(1) / 20)
            and bool(h_r < flint.arb(31) / 100)
            and (z_r + sum(c * tv for c, tv in zip(cs, t_pos, strict=True))) % mod_pos
            == 0
        ):
            recovered = True
    chk.check('LLL positive control recovers planted low-height witness', recovered)


def main() -> int:
    """Run all L13604 verification checks."""
    args = evidence_parser(
        'L13604 carry-ratio floor, monotone independence, and telescoped identity'
    ).parse_args()
    chk = Checker()
    check_carry_ratio_and_monotone_independence(chk)
    check_telescoped_orbits_and_rational_barrier(chk)
    check_exploratory_lll(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
