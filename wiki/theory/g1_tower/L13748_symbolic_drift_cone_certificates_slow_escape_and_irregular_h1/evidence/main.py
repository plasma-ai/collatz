#!/usr/bin/env python3
"""Exact int, Fraction, and 256-bit flint.arb verification suite for L13748.

Verifies:
  1. Clause (a): reciprocal exponents 5^40 < 2^55 * 3^24 and 3^24 < 2^39, and
     exact rational + 256-bit flint.arb enclosure of the Hausdorff dimension
     (3/5) * H_2((5 / (2 alpha) - 1) / (3/2)) in (0.5768506779, 0.5768506780).
  2. Clause (b): brute-force validation of cone_cost on odd residues for
     1 <= k <= 9, literal-word expanding-window certificate construction and
     exact sharpened valuation floors 1,880 bits (m = 16, E_* = 11,264) and
     5,522 bits (m = 32, E_* = 33,216), perturbed/history/one-mode controls,
     and 256-bit flint.arb analytical order check.
  3. Clause (c): exact two-coin formula vs cone_cost at k = 44, 268 and
     compressed modular check at rank k = 12 + 2^1893 (clearance 292,
     floor(log_2 S_N) = 1887).
  4. Clause (d): exponent inequalities 2^79 < 3^50 and 3^5 < 2^8, plus an
     8-hop extremal alternating irregular H1 replay verifying exact shifted
     row bounds and exact valuations v_2(3^(D_i) U + C_i^+) = c_i + d_i.
"""

from __future__ import annotations

import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def v2(x: int) -> int:
    """Return 2-adic valuation of a nonzero integer."""
    if x == 0:
        msg = 'v2(0) is undefined'
        raise ValueError(msg)
    return (x & -x).bit_length() - 1


def floor_log2_frac(x: Fraction) -> int:
    """Return exact floor(log_2(x)) for a positive Fraction."""
    if x <= 0:
        msg = 'floor_log2_frac requires positive input'
        raise ValueError(msg)
    guess = x.numerator.bit_length() - x.denominator.bit_length()
    return guess - int(x < Fraction(2) ** guess)


def atanh_log(t: Fraction, bits: int = 112) -> tuple[Fraction, Fraction]:
    """Return certified rational enclosure [lo, hi] for 2*atanh(t), 0 <= t <= 1/3."""
    if not (0 <= t <= Fraction(1, 3)):
        msg = 'atanh_log requires 0 <= t <= 1/3'
        raise ValueError(msg)
    a, b = t.as_integer_ratio()
    scale = 1 << bits
    power = scale * a // b
    lower = 0
    j = 0
    while power:
        lower += 2 * (power // (2 * j + 1))
        power = power * (a * a) // (b * b)
        j += 1
    return Fraction(lower, scale), Fraction(lower + 5 * j + 3, scale)


def log2_bounds(
    x: Fraction, ln2_pair: tuple[Fraction, Fraction], bits: int = 112
) -> tuple[Fraction, Fraction]:
    """Return certified rational enclosure [lo, hi] for log_2(x)."""
    k = floor_log2_frac(x)
    u = x / (Fraction(2) ** k)
    lo, hi = atanh_log((u - 1) / (u + 1), bits=bits)
    return k + lo / ln2_pair[1], k + hi / ln2_pair[0]


def ordinary_row(word: str) -> tuple[int, int, int]:
    """Return cleared affine map (u, v, scale) representing (u*x + v)/scale for word."""
    u, v, scale = 1, 0, 1
    for ch in word:
        if ch == '1':
            u, v = 3 * u, 3 * v + scale
        scale <<= 1
    return u, v, scale


def cone_cost(r: int, mod: int) -> int:
    """Return exact H_-(r, mod) = min{a + b > 0 : a, b >= 0, a*r + b == 0 mod mod}."""
    ux, uy, lx, ly = 0, mod, 1, -r
    best = mod
    while ly and uy:
        mult = uy // (-ly)
        ux, uy = ux + mult * lx, uy + mult * ly
        if ux + uy < best:
            best = ux + uy
        if not uy:
            break
        mult = (-ly) // uy
        lx, ly = lx + mult * ux, ly + mult * uy
    return best


def check_clause_a_drift_and_dimension(chk: Checker) -> None:
    """Verify reciprocal exponents and Hausdorff dimension in (0.5768506779, 0.5768506780)."""
    exp_ok = (5**40 < (1 << 55) * (3**24)) and (3**24 < (1 << 39))

    ln2_pair = atanh_log(Fraction(1, 3))
    theta_pair = log2_bounds(Fraction(3), ln2_pair)
    alpha_ok = (Fraction(79, 50) < theta_pair[0]) and (theta_pair[1] < Fraction(8, 5))

    p0 = (Fraction(5, 2) / theta_pair[1] - 1) * Fraction(2, 3)
    p1 = (Fraction(5, 2) / theta_pair[0] - 1) * Fraction(2, 3)

    def entropy_end(p_val: Fraction, end: int) -> Fraction:
        return (
            -p_val * log2_bounds(p_val, ln2_pair)[1 - end]
            - (1 - p_val) * log2_bounds(1 - p_val, ln2_pair)[1 - end]
        )

    dim0 = Fraction(3, 5) * entropy_end(p0, 0)
    dim1 = Fraction(3, 5) * entropy_end(p1, 1)
    dim_rat_ok = Fraction('0.5768506779') < dim0 <= dim1 < Fraction('0.5768506780')

    # 256-bit flint.arb cross-check.
    ctx.prec = 256
    ln2_a = arb(2).log()
    alpha_a = arb(3).log() / ln2_a
    p_a = (arb(5) / (arb(2) * alpha_a) - arb(1)) * (arb(2) / arb(3))
    h2_a = -(
        p_a * (p_a.log() / ln2_a) + (arb(1) - p_a) * ((arb(1) - p_a).log() / ln2_a)
    )
    dim_a = (arb(3) / arb(5)) * h2_a
    dim_arb_ok = bool(dim_a > arb('0.5768506779')) and bool(dim_a < arb('0.5768506780'))

    chk.check(
        'Clause (a) reciprocal exponents and dim = (3/5) H_2(p) in (0.5768506779, 0.5768506780)',
        exp_ok and alpha_ok and dim_rat_ok and dim_arb_ok,
    )


def eval_ramp_certificate(
    m: int,
    *,
    jitter: bool = False,
    history: str = '',
    h: int = 2,
    j: int = 1,
    d_init: int = 64,
    g_init: int = 24,
    suffix: str = '010',
) -> tuple[bool, int, int, int, int, int]:
    """Build literal-word expanding certificate; return (ok, N, E_*, explicit, sharpened, opt)."""
    ell = h + j
    modes = sorted({0, j})
    s = len(modes)
    coeff = [1]
    root_shift = 0
    for k in range(1, m + 1):
        for e in modes:
            left = -(1 << (ell * k - e))
            right = 3 ** (h * k)
            root_shift += ell * k - e
            nxt = [0] * (len(coeff) + 1)
            for idx, c in enumerate(coeff):
                nxt[idx] += c * left
                nxt[idx + 1] += c * right
            coeff = nxt

    a, b, scale = ordinary_row(history)
    rows: list[tuple[int, int, int]] = []
    for i in range((s + 2) * m):
        if m <= i <= (s + 1) * m:
            rows.append((a, b + scale, scale))
        depth = d_init + h * i + (i.bit_count() % 2 if jitter else 0)
        word = '1' * depth + '0' * (g_init + j * i) + suffix
        u, v, den = ordinary_row(word)
        a, b, scale = u * a, u * b + v * scale, den * scale

    n_bits = scale.bit_length() - 1
    residue = (-b * pow(a, -1, scale)) % scale
    clear = rows[-1][2]
    a_cert = sum(c * x * (clear // d) for c, (x, y, d) in zip(coeff, rows))
    b_cert = sum(c * y * (clear // d) for c, (x, y, d) in zip(coeff, rows))
    ok = a_cert > 0 and b_cert > 0

    e_star = min(v2(a_cert * residue + b_cert), n_bits + v2(a_cert))
    nu = m * (d_init + g_init + len(suffix)) + ell * (m * m + m * (m - 1) // 2) + root_shift
    theorem_order = nu + v2(clear)
    if not jitter and e_star < theorem_order:
        ok = False
    order = e_star if jitter else theorem_order

    a_scaled, b_scaled = a_cert, b_cert
    if n_bits >= order:
        a_scaled <<= n_bits - order
        b_scaled <<= n_bits - order
    else:
        div = 1 << (order - n_bits)
        if a_scaled % div != 0 or b_scaled % div != 0:
            ok = False
        a_scaled //= div
        b_scaled //= div

    if (a_scaled * residue + b_scaled) % scale != 0:
        ok = False
    explicit = n_bits - (a_scaled + b_scaled - 1).bit_length()
    sharpened = explicit + e_star - order
    opt = n_bits - (cone_cost(residue, scale) - 1).bit_length()
    return ok, n_bits, e_star, explicit, sharpened, opt


def check_clause_b_cone_certificates(chk: Checker, quick: bool) -> None:
    """Verify brute-force cone_cost, analytical m=16/32 orders, and literal certificates."""
    # 1. Brute-force cone_cost check for 1 <= power <= 9.
    brute_ok = True
    for power in range(1, 10):
        mod = 1 << power
        for r in range(1, mod, 2):
            brute = min([mod] + [x + ((-x * r) % mod) for x in range(1, mod)])
            if cone_cost(r, mod) != brute:
                brute_ok = False
                break
    chk.check(
        'Clause (b) exact cone_cost matches exhaustive brute force on all odd residues for 1 <= N <= 9',
        brute_ok,
    )

    # 2. Analytical 256-bit flint.arb check for m = 16 and m = 32 (runs in both quick and full).
    ctx.prec = 256
    alpha_a = arb(3).log() / arb(2).log()
    ana_ok = True
    for m, exp_t, exp_t0, exp_nu, exp_estar, exp_thm, exp_sharp in [
        (16, 7752, 800, 3384, 11264, 1752, 1880),
        (32, 22416, 3136, 10608, 33216, 5330, 5522),
    ]:
        i_end = 3 * m
        t_val = 91 * i_end + 3 * (i_end * (i_end - 1) // 2)
        t0_val = m * (3 * m + 2)
        nu_val = m * 91 + 3 * (m * m + m * (m - 1) // 2) + t0_val
        d_2m = 64 + 4 * m
        estar_val = t_val + nu_val + d_2m
        pow3_exp = 2 * m * (m + 1) + 65 * i_end + 2 * (i_end * (i_end - 1) // 2)
        log2_bstar = arb(pow3_exp) * alpha_a - arb(t_val - 1)
        # 255/256 < F(1,1) / B_* < 257/256 => |log_2(F/B_*)| < 1/64
        log2_f_lo = log2_bstar - arb(1) / arb(64)
        log2_f_hi = log2_bstar + arb(1) / arb(64)
        thm_floor_lo = arb(nu_val) - log2_f_hi
        thm_floor_hi = arb(nu_val) - log2_f_lo
        if not (
            t_val == exp_t
            and t0_val == exp_t0
            and nu_val == exp_nu
            and estar_val == exp_estar
            and 6 * m * m - t0_val > d_2m
            and bool(arb(exp_thm) < thm_floor_lo)
            and bool(thm_floor_hi < arb(exp_thm + 1))
            and exp_thm + d_2m == exp_sharp
        ):
            ana_ok = False
    chk.check(
        'Clause (b) 256-bit analytical size/order check: m=16 (1,752 -> 1,880 bits, E_*=11,264) and m=32 (5,330 -> 5,522 bits, E_*=33,216)',
        ana_ok,
    )

    # 3. Literal-word certificate construction checks.
    cases: list[tuple[dict[str, object], tuple[int, int, int, int, int]]] = [
        ({'m': 8}, (4400, 4320, 647, 743, 2200)),
        ({'m': 16}, (11872, 11264, 1752, 1880, 5935)),
        ({'m': 16, 'history': '101000100'}, (11881, 11273, 1752, 1880, 5940)),
        ({'m': 24, 'h': 1, 'j': 0, 'd_init': 16, 'g_init': 10, 'suffix': ''}, (4428, 4216, 668, 732, 2213)),
        ({'m': 8, 'jitter': True}, (4416, 3137, -459, -459, 2207)),
        ({'m': 16, 'jitter': True}, (11904, 7936, -1487, -1487, 5953)),
    ]
    if not quick:
        cases.extend(
            [
                ({'m': 32}, (36032, 33216, 5330, 5522, 18015)),
                ({'m': 32, 'jitter': True}, (36096, 22721, -5049, -5049, 18047)),
                (
                    {'m': 20, 'h': 3, 'j': 1, 'd_init': 24, 'g_init': 10, 'suffix': ''},
                    (15360, 13964, 1123, 1267, 7677),
                ),
            ]
        )

    lit_ok = True
    for kwargs, expected in cases:
        ok, n_b, e_s, expl, sharp, opt = eval_ramp_certificate(**kwargs)  # type: ignore[arg-type]
        if not ok or (n_b, e_s, expl, sharp, opt) != expected:
            lit_ok = False
            break

    chk.check(
        f'Clause (b) literal-word certificate reconstruction ({len(cases)} cases, exact sharpened 1,880'
        + (' and 5,522 bits)' if not quick else ' bits in quick mode)'),
        lit_ok,
    )


def check_clause_c_slow_escape_plateau(chk: Checker) -> None:
    """Verify exact two-coin formula and nested-plateau control through rank 12 + 2^1893."""
    g0 = (3**80).bit_length() - 80
    g1 = (3**160).bit_length() - 160
    xstar = Fraction((3**160) - (1 << 160), (1 << (160 + g1)) - (3**160))
    prefix = ('1' * 80 + '0' * g0) * 11 + '1' * 80 + '0' * 160
    a, b, d = ordinary_row(prefix)
    entrance = (d * xstar - b) / a
    p_num, q_den = entrance.as_integer_ratio()
    big_a, small_b = max(p_num, q_den), min(p_num, q_den)

    ok = (
        (g0, g1) == (47, 94)
        and (3 * 160 - 2 * g1 == 292)
        and p_num > 0
        and (q_den & 1) == 1
        and floor_log2_frac(Fraction(big_a)) == 1887
    )
    for k in (44, 268, 12 + (1 << 1893)):
        n_prec = len(prefix) + (k - 12) * (160 + g1) + 161
        u_small = (pow(2, n_prec, big_a) * pow(small_b, -1, big_a)) % big_a
        correction = (big_a - small_b) * u_small
        if not (0 <= correction < big_a * big_a and n_prec > 3 * big_a.bit_length() and big_a > (1 << 1887)):
            ok = False
        if k < 1000:
            mod = 1 << n_prec
            r = (p_num * pow(q_den, -1, mod)) % mod
            if (mod + correction) // big_a != cone_cost(r, mod):
                ok = False

    chk.check(
        'Clause (c) exact two-coin formula (k=44, 268) and compressed plateau check at rank 12 + 2^1893 (floor 1,887 bits, clr 292)',
        ok,
    )


def check_clause_d_irregular_h1(chk: Checker) -> None:
    """Verify exponent bounds and 8-hop extremal alternating irregular H1 raw shifted rows."""
    ok = ((1 << 79) < 3**50) and (3**5 < (1 << 8))
    depth = 64
    word = ''
    for i in range(8):
        gap = (29 * depth) // 50 if (i & 1) else 1
        ones = min((gap * 3) // 5, max(0, gap - 2))
        stretch = '0' + '1' * ones + '0' * (gap - ones - 1)
        dep2 = (13 * depth) // 8 if (i & 1) else (8 * depth + 4) // 5
        if not (
            8 * depth <= 5 * dep2
            and 8 * dep2 <= 13 * depth
            and 3 * gap < 3 * dep2 - 2 * gap < 5 * depth
        ):
            ok = False
            break
        a, b, m_scale = ordinary_row(word)
        shift = b + m_scale - a
        if not (0 <= shift <= len(word) * a):
            ok = False
            break
        if i >= 1 and shift <= 0:
            ok = False
            break
        bits = word + '1' * depth + '0'
        u, v, den = ordinary_row(bits)
        u_ent = ((-v * pow(u, -1, den)) % den) + 1
        if v2(a * u_ent + shift) != len(word) + depth:
            ok = False
            break
        word += '1' * depth + stretch
        depth = dep2

    chk.check(
        'Clause (d) 2^79 < 3^50, 3^5 < 2^8, and 8-hop extremal irregular H1 raw shifted rows with exact valuations',
        ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13748 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13748: symbolic drift dimension, expanding cone certificates, slow-escape plateau, and irregular H1 family.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13748 checks [{"quick" if quick else "full"}]')

    check_clause_a_drift_and_dimension(chk)
    check_clause_b_cone_certificates(chk, quick=quick)
    check_clause_c_slow_escape_plateau(chk)
    check_clause_d_irregular_h1(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
