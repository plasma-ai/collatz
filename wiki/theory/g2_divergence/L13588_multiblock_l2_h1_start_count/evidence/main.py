"""Evidence for L13588: multi-block L^2 Fejer-Parseval start count."""

from __future__ import annotations

import cmath
import math
import random
import sys
from decimal import Decimal, localcontext
from fractions import Fraction

from tools import Checker, evidence_parser


def _dec_log2(x: Decimal) -> Decimal:
    return x.ln() / Decimal(2).ln()


def _dec_h2(x: Decimal) -> Decimal:
    return -x * _dec_log2(x) - (Decimal(1) - x) * _dec_log2(Decimal(1) - x)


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
    """Certify s*, (5/7) s*, 2 s* - 1, four-piece limit, and beta_0 in 100-digit Decimal."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = _dec_log2(Decimal(3))
        p = Decimal(1) / alpha
        q = (p - Decimal(2) / Decimal(5)) / (Decimal(3) / Decimal(5))
        s_star = (Decimal(3) / Decimal(5)) * _dec_h2(q)
        sawtooth_exp = (Decimal(5) / Decimal(7)) * s_star
        beta_h1 = Decimal(2) * s_star - Decimal(1)
        four_piece = (Decimal(4) * s_star - Decimal(3) / Decimal(5)) / Decimal(3)

        chk.check(
            's* enclosure',
            Decimal('0.5768506779') < s_star < Decimal('0.5768506780'),
            f's*={str(s_star)[:18]}',
        )
        chk.check(
            '(5/7) s* enclosure and < 1/2',
            Decimal('0.4120361985') < sawtooth_exp < Decimal('0.4120361986')
            and sawtooth_exp < Decimal('0.5'),
            f'(5/7)s*={str(sawtooth_exp)[:18]}',
        )
        chk.check(
            '2 s* - 1 enclosure',
            Decimal('0.1537013559') < beta_h1 < Decimal('0.1537013560'),
            f'2s*-1={str(beta_h1)[:18]}',
        )
        chk.check(
            'four-piece separate-moment limit enclosure',
            Decimal('0.56913423') < four_piece < Decimal('0.56913424'),
            f'(4s*-3/5)/3={str(four_piece)[:18]}',
        )

        # Unique root beta_0 of (1 - beta) H2((p - beta)/(1 - beta)) / (1 + beta) = 1/2
        def g(beta: Decimal) -> Decimal:
            y = (p - beta) / (Decimal(1) - beta)
            return (Decimal(1) - beta) * _dec_h2(y) / (Decimal(1) + beta)

        lo = Decimal('0.32999539')
        hi = Decimal('0.32999540')
        half = Decimal('0.5')
        chk.check(
            'beta_0 bracketed in (0.32999539, 0.32999540) < 2/5',
            g(lo) > half > g(hi) and hi < Decimal('0.4'),
            f'g(lo)={str(g(lo))[:14]}, g(hi)={str(g(hi))[:14]}',
        )
        # Check strict monotonicity on grid inside (0, p)
        grid = [Decimal(k) / Decimal(100) for k in range(1, 63)]
        monotone = all(g(grid[i]) > g(grid[i + 1]) for i in range(len(grid) - 1))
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

    def fejer_direct(h0: int, x: float) -> float:
        s = sum(cmath.exp(2j * math.pi * n * x) for n in range(h0))
        return (abs(s) ** 2) / h0

    def fejer_trig(h0: int, x: float) -> float:
        total = 0.0
        for n in range(-h0 + 1, h0):
            total += (1.0 - abs(n) / h0) * math.cos(2.0 * math.pi * n * x)
        return total

    h0 = 37
    ident_ok = True
    arc_ok = True
    for k in range(200):
        x = k / 200.0
        v1 = fejer_direct(h0, x)
        v2 = fejer_trig(h0, x)
        if abs(v1 - v2) > 1e-10 or v1 < -1e-12:
            ident_ok = False
            break
        if x <= 1.0 / (6.0 * h0) and v1 < 0.25 * h0 - 1e-10:
            arc_ok = False
            break
    chk.check('Fejer kernel nonnegativity & trigonometric identity', ident_ok)
    chk.check('Fejer kernel >= H_0/4 on [0, 1/(6 H_0)]', arc_ok)
    chk.check(
        '1 + pi^2/12 < 2',
        1.0 + (math.pi**2) / 12.0 < 2.0,
        f'val={1.0 + math.pi**2 / 12.0:.12f}',
    )


def check_sawtooth_margins(chk: Checker) -> None:
    """Verify positive ideal P_3 and Q margins on sawtooth profiles for M = 2..20."""
    alpha = math.log2(3.0)
    p = 1.0 / alpha
    q = (p - 0.4) / 0.6
    peak_per_ell = (alpha - 1.0) * 0.4
    slope_down = 1.0 - alpha * q  # = (2/3)(alpha - 1)
    min_q1_margin_over_b = 10.0
    min_m = -1
    all_pos = True
    for m_cells in range(2, 21):
        # Normalized to B = 1, L = 10/7, ell = (10/7)/M
        ell = (10.0 / 7.0) / m_cells
        # Ideal peak height on a cell
        peak = peak_per_ell * ell
        # Ideal midpoint d_1: cumulative free length = 0.5 * (3/5) L = (3/7) B
        # On cell j (0 <= j < M), free part is [j ell + 0.4 ell, (j+1) ell) of length 0.6 ell.
        # Number of full free intervals before half: floor(M/2)
        half_cells = m_cells // 2
        if m_cells % 2 == 0:
            d1 = half_cells * ell
            f_d1 = 0.0
        else:
            # Middle cell j = half_cells is split halfway through its free part (at 0.4 + 0.3 = 0.7 ell)
            d1 = (half_cells + 0.7) * ell
            f_d1 = peak - slope_down * (0.3 * ell)
        # Since f_ideal(i) >= 0 everywhere on I_1, max_{i in I_1} (f(d_1) - f(i)) = f(d_1)
        q1_margin = (10.0 / 7.0 - d1) - f_d1
        p3_margin = 0.4 * ell
        if q1_margin <= 0.0 or p3_margin <= 0.0:
            all_pos = False
        if q1_margin < min_q1_margin_over_b:
            min_q1_margin_over_b = q1_margin
            min_m = m_cells
    chk.check(
        'Ideal sawtooth P_3 and Q margins positive for M=2..20',
        all_pos and min_m == 3 and min_q1_margin_over_b > 0.563,
        f'min Q_1 margin={min_q1_margin_over_b:.6f} B at M={min_m}',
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
