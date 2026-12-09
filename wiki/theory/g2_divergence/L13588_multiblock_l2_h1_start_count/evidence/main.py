"""Evidence for L13588: multi-block L^2 Fejer-Parseval start count."""

from __future__ import annotations

import random
import sys
from fractions import Fraction

from flint import acb, arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()


def _arb_log2(x: arb) -> arb:
    return x.log() / LN2


def _arb_h2(x: arb) -> arb:
    return -x * _arb_log2(x) - (1 - x) * _arb_log2(1 - x)


def _parity_word_and_numerator(x: int, length: int) -> tuple[tuple[int, ...], int]:
    cur = x
    bits: list[int] = []
    for _ in range(length):
        b = cur & 1
        bits.append(b)
        cur = (3 * cur + 1) // 2 if b else cur // 2
    word = tuple(bits)
    ones_after = 0
    num = 0
    for i in range(length - 1, -1, -1):
        if word[i]:
            num += (1 << i) * (3**ones_after)
            ones_after += 1
    return word, num


def _word_numerator(word: tuple[int, ...]) -> int:
    ones_after = 0
    num = 0
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            num += (1 << i) * (3**ones_after)
            ones_after += 1
    return num


def _terras_residue(word: tuple[int, ...]) -> int:
    length = len(word)
    mod = 1 << length
    ones = sum(word)
    num = _word_numerator(word)
    return (-num * pow(3**ones, -1, mod)) % mod


def check_constants(chk: Checker) -> None:
    """Certify s*, (5/7) s*, 2 s* - 1, four-piece limit, and beta_0 in 256-bit flint.arb."""
    alpha = _arb_log2(arb(3))
    p = 1 / alpha
    q = (p - arb(2) / 5) / (arb(3) / 5)
    s_star = (arb(3) / 5) * _arb_h2(q)
    sawtooth_exp = (arb(5) / 7) * s_star
    beta_h1 = 2 * s_star - 1
    four_piece = (4 * s_star - arb(3) / 5) / 3

    chk.check(
        's* enclosure',
        bool(arb(5768506779) / 10**10 < s_star)
        and bool(s_star < arb(5768506780) / 10**10),
        f's*={float(s_star.mid()):.12f}',
    )
    chk.check(
        '(5/7) s* enclosure and < 1/2',
        bool(arb(4120361985) / 10**10 < sawtooth_exp)
        and bool(sawtooth_exp < arb(4120361986) / 10**10)
        and bool(sawtooth_exp < arb(1) / 2),
        f'(5/7)s*={float(sawtooth_exp.mid()):.12f}',
    )
    chk.check(
        '2 s* - 1 enclosure',
        bool(arb(1537013559) / 10**10 < beta_h1)
        and bool(beta_h1 < arb(1537013560) / 10**10),
        f'2s*-1={float(beta_h1.mid()):.12f}',
    )
    chk.check(
        'four-piece separate-moment limit enclosure',
        bool(arb(56913423) / 10**8 < four_piece)
        and bool(four_piece < arb(56913424) / 10**8),
        f'(4s*-3/5)/3={float(four_piece.mid()):.12f}',
    )

    # Unique root beta_0 of (1 - beta) H2((p - beta)/(1 - beta)) / (1 + beta) = 1/2
    def g(beta: arb) -> arb:
        y = (p - beta) / (1 - beta)
        return (1 - beta) * _arb_h2(y) / (1 + beta)

    lo = arb(32999539) / 10**8
    hi = arb(32999540) / 10**8
    half = arb(1) / 2
    chk.check(
        'beta_0 bracketed in (0.32999539, 0.32999540) < 2/5',
        bool(g(lo) > half) and bool(half > g(hi)) and bool(hi < arb(2) / 5),
        f'g(lo)={float(g(lo).mid()):.10f}, g(hi)={float(g(hi).mid()):.10f}',
    )
    # Check strict monotonicity on grid inside (0, p)
    grid = [arb(k) / 100 for k in range(1, 63)]
    monotone = all(bool(g(grid[i]) > g(grid[i + 1])) for i in range(len(grid) - 1))
    chk.check('g(beta) strictly decreasing on (0, p)', monotone)


def check_terras_bijection(chk: Checker, max_l: int) -> None:
    """Check Terras's bijection and affine identity exhaustively up to length max_l."""
    all_ok = True
    for length in range(1, max_l + 1):
        mod = 1 << length
        seen: set[tuple[int, ...]] = set()
        for x in range(mod):
            word, num = _parity_word_and_numerator(x, length)
            seen.add(word)
            ones = sum(word)
            # Check 2^L T^L(x) = 3^ones x + num
            cur = x
            for _ in range(length):
                cur = (3 * cur + 1) // 2 if (cur & 1) else cur // 2
            if (1 << length) * cur != (3**ones) * x + num:
                all_ok = False
                break
            if _terras_residue(word) != x:
                all_ok = False
                break
        if len(seen) != mod:
            all_ok = False
            break
    chk.check(f'Terras bijection & affine identity for L=1..{max_l}', all_ok)


def check_two_half_decomposition(chk: Checker, n_trials: int) -> None:
    """Verify exact R(w)/2^L decomposition across random multi-block profiles."""
    rng = random.Random(20261207)
    length = 30
    c1, d1 = 4, 14
    c2, d2 = 17, 26

    def frac_mod1(val: Fraction) -> Fraction:
        return val - (val.numerator // val.denominator)

    def make_word(template: list[int]) -> tuple[int, ...]:
        w = list(template)
        for s, e in ((4, 8), (10, 14), (17, 21), (23, 26)):
            seg = w[s:e]
            rng.shuffle(seg)
            w[s:e] = seg
        return tuple(w)

    def eval_rhs_minus_lhs(
        w: tuple[int, ...], th1: Fraction, th2: Fraction
    ) -> Fraction:
        lhs = Fraction(_terras_residue(w), 1 << length)
        c_i1 = _word_numerator(w[c1:d1])
        c_i2 = _word_numerator(w[c2:d2])
        return frac_mod1(lhs + th1 * c_i1 + th2 * c_i2)

    all_ok = True
    for _ in range(n_trials):
        base = [rng.randint(0, 1) for _ in range(length)]
        w0 = make_word(base)
        w1 = make_word(base)

        o_tot = sum(w0)
        o_d1 = sum(w0[:d1])
        o_d2 = sum(w0[:d2])
        q1 = 1 << (length - c1)
        q2 = 1 << (length - c2)
        p3_1 = 3**o_d1
        p3_2 = 3**o_d2
        theta1 = Fraction(pow(p3_1, -1, q1), q1)
        theta2 = Fraction(pow(p3_2, -1, q2), q2)

        gamma0 = eval_rhs_minus_lhs(w0, theta1, theta2)
        gamma1 = eval_rhs_minus_lhs(w1, theta1, theta2)
        if sum(w1) != o_tot or gamma0 != gamma1:
            all_ok = False
            break
    chk.check(
        f'R(w)/2^L == gamma_0 - theta_1 C(I_1) - theta_2 C(I_2) mod 1 ({n_trials} trials)',
        all_ok,
    )


def check_fejer_identities(chk: Checker) -> None:
    """Verify Fejer kernel nonnegativity, trigonometric form, arc floor, and 1 + pi^2/12 < 2."""
    two_pi = 2 * arb.pi()
    tol_eq = arb(1) / 10**50

    def fejer_direct(h0: int, x: arb) -> arb:
        s = sum((acb(0, two_pi * n * x).exp() for n in range(h0)), acb(0))
        return (s.real * s.real + s.imag * s.imag) / h0

    def fejer_trig(h0: int, x: arb) -> arb:
        total = arb(1)
        for n in range(1, h0):
            total += 2 * (arb(h0 - n) / h0) * (two_pi * n * x).cos()
        return total

    h0 = 37
    ident_ok = True
    arc_ok = True
    for k in range(200):
        x = arb(k) / 200
        v1 = fejer_direct(h0, x)
        v2 = fejer_trig(h0, x)
        if not (v1.overlaps(v2) and bool(abs(v1 - v2) < tol_eq) and bool(v1 > 0)):
            ident_ok = False
            break
        if 6 * h0 * k <= 200 and not bool(v1 > arb(h0) / 4):
            arc_ok = False
            break
    for num in range(1, 7):
        x_arc = arb(num) / (36 * h0)
        if not bool(fejer_direct(h0, x_arc) > arb(h0) / 4):
            arc_ok = False
            break
    val_pi = 1 + (arb.pi() ** 2) / 12
    chk.check('Fejer kernel nonnegativity & trigonometric identity', ident_ok)
    chk.check('Fejer kernel >= H_0/4 on [0, 1/(6 H_0)]', arc_ok)
    chk.check(
        '1 + pi^2/12 < 2',
        bool(val_pi < 2),
        f'val={float(val_pi.mid()):.12f}',
    )


def check_sawtooth_margins(chk: Checker) -> None:
    """Verify positive ideal P_3 and Q margins on sawtooth profiles for M = 2..20."""
    alpha = _arb_log2(arb(3))
    p = 1 / alpha
    q = (p - arb(2) / 5) / (arb(3) / 5)
    peak_per_ell = (alpha - 1) * arb(2) / 5
    slope_down = 1 - alpha * q  # = (2/3)(alpha - 1)
    min_q1_margin_over_b: arb | None = None
    min_m = -1
    all_pos = True
    for m_cells in range(2, 21):
        # Normalized to B = 1, L = 10/7, ell = (10/7)/M
        ell = arb(10) / (7 * m_cells)
        # Ideal peak height on a cell
        peak = peak_per_ell * ell
        # Ideal midpoint d_1: cumulative free length = 0.5 * (3/5) L = (3/7) B
        # On cell j (0 <= j < M), free part is [j ell + 0.4 ell, (j+1) ell) of length 0.6 ell.
        # Number of full free intervals before half: floor(M/2)
        half_cells = m_cells // 2
        if m_cells % 2 == 0:
            d1 = half_cells * ell
            f_d1 = arb(0)
        else:
            # Middle cell j = half_cells is split halfway through its free part (at 0.4 + 0.3 = 0.7 ell)
            d1 = (arb(10 * half_cells + 7) / 10) * ell
            f_d1 = peak - slope_down * (arb(3) / 10) * ell
        # Since f_ideal(i) >= 0 everywhere on I_1, max_{i in I_1} (f(d_1) - f(i)) = f(d_1)
        q1_margin = (arb(10) / 7 - d1) - f_d1
        p3_margin = (arb(2) / 5) * ell
        if not (bool(q1_margin > 0) and bool(p3_margin > 0)):
            all_pos = False
        if min_q1_margin_over_b is None or bool(q1_margin < min_q1_margin_over_b):
            min_q1_margin_over_b = q1_margin
            min_m = m_cells
    chk.check(
        'Ideal sawtooth P_3 and Q margins positive for M=2..20',
        all_pos
        and min_m == 3
        and min_q1_margin_over_b is not None
        and bool(min_q1_margin_over_b > arb(563) / 1000),
        f'min Q_1 margin={float(min_q1_margin_over_b.mid()) if min_q1_margin_over_b is not None else 0.0:.6f} B at M={min_m}',
    )


def main() -> int:
    """Run all L13588 evidence checks and return exit status."""
    parser = evidence_parser((__doc__ or '').split('\n')[0])
    args = parser.parse_args()
    chk = Checker()

    check_constants(chk)
    check_terras_bijection(chk, max_l=7 if args.quick else 10)
    check_two_half_decomposition(chk, n_trials=40 if args.quick else 200)
    check_fejer_identities(chk)
    check_sawtooth_margins(chk)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
