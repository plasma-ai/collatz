"""Check the critical moments and Wiener intervals of L14458.

Run from the repository root with
uv run --no-sync python wiki/theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/evidence/main.py

The default checks all intervals and the scalar cutoffs. Use --quick for
endpoint intervals only or --all-heavy for the continuum certificates too.
The latter reconstructs three integer vectors and needs several GiB of RAM.
"""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

import gmpy2
import mpmath as mp
import numpy as np
from tools import Checker, evidence_parser

# For each bias, give the upper log bound, final s and expected interval count.
# Each group lists k, truncation degree and successive endpoints times 10000.
# fmt: off
PARTITIONS = (
    (Fraction(1, 5), Fraction(29, 100), Fraction(53, 25), 31, (
        (2, 10, (
            7000, 11000, 14000, 16000, 17000, 18000, 18500, 19000, 19500, 20000,
            20200, 20500, 20700, 20800, 20900, 20950, 21000, 21060, 21100, 21120,
            21140, 21150, 21160, 21170, 21180, 21185, 21190, 21192, 21195, 21198,
            21200,
        )),
    )),
    (Fraction(1, 4), Fraction(41, 100), Fraction(8, 5), 67, (
        (2, 12, (
            5000, 8000, 10000, 11000, 12000, 12500, 13000, 13500, 14000, 14200, 14500,
            14800, 15000, 15100, 15200, 15300, 15400, 15450, 15500, 15520, 15550,
            15580, 15600, 15620, 15630, 15640, 15650, 15660,
        )),
        (3, 12, (
            15700, 15720, 15740, 15750, 15760, 15770, 15780, 15785, 15790, 15795,
            15800,
        )),
        (4, 12, (
            15820, 15840, 15850, 15860, 15870, 15875, 15880,
        )),
        (5, 14, (
            15896,
        )),
        (4, 12, (
            15898, 15900,
        )),
        (5, 14, (
            15910, 15920, 15930, 15935, 15940, 15945, 15950, 15952, 15955, 15958,
            15960,
        )),
        (6, 14, (
            15970, 15980, 15985, 15990, 15995, 15996, 16000,
        )),
    )),
    (Fraction(1, 3), Fraction(7, 10), Fraction(26, 25), 73, (
        (2, 14, (
            2000, 4000, 5000, 6000, 7000, 7500, 8000, 8200, 8500, 8800, 9000, 9100,
            9200, 9300, 9400, 9450, 9500, 9550, 9600, 9620, 9650, 9680, 9700, 9710,
            9720, 9730, 9740, 9745, 9750,
        )),
        (3, 14, (
            9800, 9850, 9900, 9920, 9950, 9980, 10000, 10020, 10030, 10040, 10050,
            10055, 10060,
        )),
        (4, 14, (
            10100, 10120, 10140, 10150, 10170, 10180, 10190, 10200, 10210, 10215,
            10220,
        )),
        (5, 16, (
            10250, 10260, 10280, 10290, 10300, 10310, 10320, 10325, 10330, 10335,
            10340, 10342, 10345, 10348, 10350,
        )),
        (6, 16, (
            10360, 10370, 10380, 10390, 10400,
        )),
    )),
    (Fraction(17, 50), Fraction(73, 100), Fraction(1, 1), 69, (
        (2, 16, (
            2000, 4000, 5000, 6000, 6500, 7000, 7600, 8000, 8200, 8500, 8600, 8800,
            8900, 9000, 9100, 9150, 9200, 9250, 9280, 9300, 9320, 9340, 9350, 9360,
            9370, 9380, 9390, 9395, 9400,
        )),
        (3, 16, (
            9450, 9500, 9550, 9560, 9600, 9620, 9640, 9650, 9660, 9680, 9690, 9700,
            9710, 9715, 9720,
        )),
        (4, 16, (
            9750, 9780, 9800, 9820, 9840, 9850, 9860, 9870, 9875, 9880, 9885, 9890,
            9892, 9895, 9898, 9900,
        )),
        (5, 18, (
            9920, 9940, 9950, 9960, 9970, 9980, 9990, 9995, 10000,
        )),
    )),
    (Fraction(2, 5), Fraction(11, 10), Fraction(3, 4), 79, (
        (2, 22, (
            1000, 2000, 3000, 3500, 4000, 4500, 5000, 5200, 5500, 5600, 5800, 6000,
            6100, 6200, 6300, 6350, 6400, 6450, 6500, 6550, 6580, 6600, 6620, 6640,
            6650, 6660, 6670, 6680, 6685, 6690, 6695, 6700,
        )),
        (3, 24, (
            6750, 6800, 6850, 6900, 6920, 6950, 6980, 7000, 7020, 7030, 7040, 7050,
        )),
        (4, 24, (
            7100, 7120, 7150, 7180, 7200, 7220, 7230, 7240, 7250, 7260, 7265, 7270,
            7275, 7280,
        )),
        (5, 26, (
            7300, 7320, 7340, 7350, 7360, 7370, 7380, 7390, 7395, 7400,
        )),
        (6, 26, (
            7416,
        )),
        (5, 26, (
            7420,
        )),
        (6, 26, (
            7440, 7450, 7460, 7470, 7480, 7485, 7490, 7495, 7500,
        )),
    )),
    (Fraction(19, 40), Fraction(59, 25), Fraction(9, 20), 78, (
        (2, 55, (
            500, 1000, 1500, 2000, 2200, 2500, 2600, 2800, 2900, 3000, 3100, 3200,
            3300, 3350, 3400, 3450, 3500, 3520, 3550, 3580, 3600, 3620, 3640, 3650,
            3670, 3680, 3690, 3700,
        )),
        (3, 60, (
            3746,
        )),
        (2, 55, (
            3748, 3750,
        )),
        (3, 60, (
            3800, 3850, 3900, 3950, 3960, 4000, 4020, 4050, 4060, 4080, 4100, 4120,
            4130, 4140, 4150,
        )),
        (4, 75, (
            4196,
        )),
        (3, 60, (
            4200,
        )),
        (4, 75, (
            4220, 4250, 4280, 4300, 4320, 4340, 4350, 4360, 4380, 4400, 4410, 4420,
            4430, 4440, 4450, 4455, 4460, 4465, 4470, 4475, 4480, 4482, 4485, 4488,
            4490, 4492, 4495, 4496, 4498, 4500,
        )),
    )),
)
# fmt: on

# The first six fields are mask, block length, s times 1000, derivative
# allowance, constant numerator and strict upper cutoff times a billion.
# The remaining fields control the search for the integer vector.
MAJORANTS = (
    (Fraction(3, 4), 11, 1681, 1, 50836986330, 1680933899, 0.8404, 700, 6e-6, 4e-6),
    (Fraction(8, 9), 11, 1275, 3, 50836964286, 1274949740, 0.6373, 700, 6e-6, 4e-6),
    (
        Fraction(399, 400),
        10,
        1046,
        6020,
        76177105026,
        1045689566,
        0.5220,
        750,
        7e-5,
        5e-5,
    ),
)


def norm_bound(r: Fraction, s: Fraction, k: int, degree: int) -> Fraction:
    """Enclose the absolute coefficient sum of the squared modulus."""
    scale = 10**9
    term = Fraction(1)
    coefficients = []
    for i in range(degree + 1):
        coefficients.append(int(scale * term))
        term *= (s / 2 - i) * r / (i + 1)
    error = Fraction(degree + 1, scale) + abs(term) / (1 - r)
    mass = sum(map(abs, coefficients))
    width = (mass ** (2 * k)).bit_length() + 1
    center = 1 << (width - 1)

    # Evaluate signed polynomials at a large power of two. A common
    # offset in each output digit permits ordinary unsigned unpacking.
    def pack(values: list[int]) -> Any:
        return gmpy2.pack([max(v, 0) for v in values], width) - gmpy2.pack(
            [max(-v, 0) for v in values], width
        )

    product = 1
    for j in range(k):
        stride = 2**j * 3 ** (k - 1 - j)
        values = [0] * (degree * stride + 1)
        values[::stride] = coefficients
        product *= pack(values) * pack(values[::-1])
    length = 2 * degree * (3**k - 2**k) + 1
    digits = gmpy2.unpack(product + gmpy2.pack([center] * length, width), width)
    if len(digits) != length:
        raise ArithmeticError('unexpected polynomial length')
    total = sum(abs(int(d) - center) for d in digits)
    norm = Fraction(mass, scale)
    return (
        Fraction(total, scale ** (2 * k)) + (norm + error) ** (2 * k) - norm ** (2 * k)
    )


def check_grid(checker: Checker, quick: bool) -> None:
    """Verify the partitions and compare with the clipped lower bound."""
    for p, limit, end, count, groups in PARTITIONS:
        r = p / (1 - p)
        exp_lower = sum(limit**i / math.factorial(i) for i in range(15))
        checker.check(f'logarithm at {p}', (1 - r) * exp_lower > 1)
        checker.check(f'clipping at {p}', 0 < end * r / 2 < Fraction(1, 3))
        a = Fraction(0)
        covered = 0
        for k, degree, points in groups:
            for point in points:
                b = Fraction(point, 10000)
                factor = 1 - limit * (b - a)
                if not (a < b <= end and factor > 0 and k >= 1 and degree >= 2):
                    raise ValueError('invalid interval')
                if not quick or b == end:
                    threshold = Fraction(3, 2) * (1 + (a * r / 2) ** 2) * factor
                    if norm_bound(r, b, k, degree) >= threshold**k:
                        raise ArithmeticError(f'Wiener bound at {p} on [{a}, {b}]')
                covered += 1
                a = b
        scope = 'last interval' if quick else f'all {count} intervals'
        checker.check(f'{p} through {end}, {scope}', a == end and covered == count)
    checker.check('entropy at one tenth', 3**10 * 9**9 > 2**10 * 10**10)
    checker.check(
        'strict lower bound at one fifth',
        (Fraction(3, 2) * (1 + Fraction(53, 200) ** 2)) ** 25 * Fraction(4, 5) ** 53
        > 1,
    )


def log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Use the atanh series with a geometric remainder after range reduction."""
    n = 0
    while x >= 2:
        x /= 2
        n += 1
    z = (x - 1) / (x + 1)
    lower = sum(2 * z**i / i for i in range(1, 41, 2))
    upper = lower + 2 * z**41 / (1 - z * z)
    if n:
        a, b = log_bounds(Fraction(3, 2))
        c, d = log_bounds(Fraction(4, 3))
        lower += n * (a + c)
        upper += n * (b + d)
    return lower, upper


def check_scalar(k: int, num: int, constant: int, upper: int) -> bool:
    """Locate the root strictly between successive nine-place decimals."""
    a, b = log_bounds(Fraction(3, 2))
    c, d = log_bounds(Fraction(2**42, constant))
    scale = num * k * 10**6
    return (
        constant * 3**k < 2 ** (42 + k)
        and (upper - 1) * d < scale * a
        and scale * b < upper * c
    )


# Adapt the fixed-point transform and interpolation test of L13720.
def check_majorant(
    mask: Fraction,
    k_b: int,
    p_s: int,
    u_b: int,
    expected: int,
    upper9: int,
    ex: float,
    rounds: int,
    eps: float,
    shrink: float,
) -> bool:
    """Reconstruct the candidate, then check independently of its construction."""
    na, da = mask.as_integer_ratio()
    lg = 25
    iv: Any = mp.iv
    iv.dps = 110
    q_s, d_deg = 1000, 3**k_b
    fs = [(2**j) * (3 ** (k_b - 1 - j)) for j in range(k_b)]
    n_s = 1 << (4 + (d_deg - 1).bit_length())
    j_arr = np.arange(n_s)
    f_arr = math.prod(
        (1 - (na / da) * np.sin(np.pi * ((j_arr * u) % n_s) / n_s) ** 2) ** ex
        for u in fs
    )
    f_arr[1] += 0.00004
    f_arr[-1] = f_arr[1]
    c0_t, a_arr = (2 / 3) ** k_b - eps, f_arr.copy()
    for _ in range(rounds):
        z_fft = np.fft.rfft(a_arr) / n_s
        y_v, t_v = z_fft[1:d_deg].real.copy(), 0.0
        for _ in range(12):
            yp = np.maximum(y_v - t_v, 0)
            dt = (yp.sum() - (1 - c0_t) / 2) / max(1, np.count_nonzero(yp))
            t_v += dt
            if abs(dt) < 1e-14:
                break
        z_fft[:] = 0
        z_fft[0], z_fft[1:d_deg] = c0_t, np.maximum(y_v - t_v, 0)
        m_arr = np.fft.irfft(z_fft * n_s, n=n_s)
        a_arr += np.maximum(2 * m_arr - a_arr, f_arr) - m_arr

    q_42 = 1 << 42
    c_int = list(
        map(
            int,
            np.maximum(0, np.floor(q_42 * (1 - shrink) * z_fft[1:d_deg].real)),
        )
    )
    c_int = [q_42 - 2 * sum(c_int), *c_int]
    if not (
        min(c_int) >= 0
        and c_int[0] + 2 * sum(c_int[1:]) == q_42
        and c_int[0] * d_deg < q_42 * (2**k_b)
    ):
        return False
    if c_int[0] != expected:
        return False
    a_q = Fraction(na * p_s, 8 * da * q_s) * sum(Fraction(fv, d_deg) ** 2 for fv in fs)
    b_q = Fraction(na * p_s, 96 * da * q_s) * sum(Fraction(fv, d_deg) ** 4 for fv in fs)
    v_q = sum(
        Fraction(r_i * r_i * c_int[r_i], q_42 * d_deg * d_deg)
        for r_i in range(1, d_deg)
    )
    if not (a_q - v_q > (b_q + a_q * a_q / 2) / 9):
        return False

    r_val = {4: Fraction(1, 3), 9: Fraction(1, 2), 400: Fraction(19, 21)}[da]
    if 4 * r_val / (1 + r_val) ** 2 != mask:
        return False
    s_val = Fraction(p_s, q_s)
    l1 = s_val * r_val / (1 - r_val)
    l2 = s_val * r_val / ((1 - r_val) ** 2) / 5
    l3 = s_val * r_val * (1 + r_val) / ((1 - r_val) ** 3) / 19
    l4 = s_val * r_val * (1 + 4 * r_val + r_val * r_val) / ((1 - r_val) ** 4) / 65
    if not (
        5 * (1 + l1**4 + 6 * l1 * l1 * l2 + 3 * l2 * l2 + 4 * l1 * l3 + l4) <= 24 * u_b
    ):
        return False

    n_fft, z_sc = 1 << lg, 1 << 54

    def mul54(x_a: Any, y_a: Any) -> Any:
        u_a, v_a = x_a >> 27, y_a >> 27
        a_l, b_l = x_a & ((1 << 27) - 1), y_a & ((1 << 27) - 1)
        return u_a * v_a + ((u_a * b_l + a_l * v_a + ((a_l * b_l) >> 27)) >> 27)

    def part54(x_iv: Any) -> int:
        x_sc = x_iv * z_sc
        y_i = int(x_sc.a)
        if not (x_sc.a > y_i - 2 and x_sc.b < y_i + 2):
            raise RuntimeError('part54 enclosure failed')
        return y_i

    cr = np.array([z_sc], dtype='int64')
    sr = np.array([0], dtype='int64')
    ix_arr = np.array([0], dtype='int64')
    while len(cr) < n_fft:
        l_cur = len(cr)
        ang = 2 * iv.pi * l_cur / n_fft
        u_c, v_c = part54(iv.cos(ang)), part54(iv.sin(ang))
        ar, ai = mul54(cr, u_c) - mul54(sr, v_c), mul54(cr, v_c) + mul54(sr, u_c)
        cr, sr, ix_arr = (
            np.r_[cr, ar],
            np.r_[sr, ai],
            np.r_[2 * ix_arr, 2 * ix_arr + 1],
        )

    del a_arr, m_arr, f_arr, j_arr, z_fft, yp, y_v
    re = np.zeros(n_fft, dtype='int64')
    re[:d_deg] = np.array(c_int, dtype='int64') * (z_sc // q_42)
    re = re[ix_arr]
    del ix_arr, ar, ai
    im = np.zeros_like(re)
    l_cur = 1
    while l_cur < n_fft:
        u_c, v_c = (
            cr[: n_fft // 2 : n_fft // (2 * l_cur)],
            sr[: n_fft // 2 : n_fft // (2 * l_cur)],
        )
        r_m, i_m = re.reshape((-1, 2 * l_cur)), im.reshape((-1, 2 * l_cur))
        a_m, b_m = r_m[:, l_cur:], i_m[:, l_cur:]
        e_m, f_m = (
            mul54(a_m, u_c) - mul54(b_m, v_c),
            mul54(a_m, v_c) + mul54(b_m, u_c),
        )
        a_m[:], b_m[:] = r_m[:, :l_cur] - e_m, i_m[:, :l_cur] - f_m
        r_m[:, :l_cur] += e_m
        i_m[:, :l_cur] += f_m
        l_cur *= 2

    m_val = 2 * re[: n_fft // 2 + 1] - c_int[0] * (z_sc // q_42)
    del re, im, u_c, v_c, r_m, i_m, a_m, b_m, e_m, f_m, sr
    b_exp = Fraction(p_s, 2 * q_s)
    coef = [b_exp]
    for h_i in range(1, 75):
        coef.append(coef[-1] * (h_i - b_exp) / (h_i + 1))
    y_f = z_sc - (na * ((z_sc - cr) // 2)) // da
    del cr
    z_f = np.full_like(y_f, z_sc)
    pow2_m = part54(iv.mpf(2) ** (-iv.mpf(p_s) / (2 * q_s)))
    while (y_f < z_sc // 2).any():
        act = y_f < z_sc // 2
        y_f[act] *= 2
        z_f[act] = mul54(z_f[act], pow2_m)
    x_f, h_f = z_sc - y_f, np.zeros_like(y_f)
    for cc in reversed(coef):
        h_f = mul54(h_f, x_f) + int(cc * z_sc)
    w_f = mul54(z_f, z_sc - mul54(h_f, x_f))
    del x_f, h_f, y_f, z_f
    j_idx = np.arange(n_fft // 2 + 1)
    t_f = np.full_like(j_idx, z_sc)
    for fv in fs:
        t_f = mul54(t_f, w_f[(j_idx * fv) % n_fft])
    diff_arr = m_val - t_f
    i_cut = n_fft // (20 * d_deg)
    h_step = Fraction(1571 * d_deg, 250 * n_fft)
    er = int(u_b * (h_step**4) * z_sc) + 1
    e_ext = np.r_[diff_arr, diff_arr[-2]]
    c_2nd = e_ext[:-2] - 2 * e_ext[1:-1] + e_ext[2:]
    margin = np.min(
        8 * np.minimum(diff_arr[i_cut:-1], diff_arr[i_cut + 1 :])
        - np.maximum(0, np.maximum(c_2nd[i_cut - 1 : -1], c_2nd[i_cut:]) + er)
    )

    return int(margin) * 10**7 > 8 * z_sc and check_scalar(k_b, p_s, c_int[0], upper9)


def main() -> int:
    parser = evidence_parser('Check Wiener bounds and critical Bernoulli moments.')
    parser.add_argument(
        '--all-heavy',
        action='store_true',
        help='Also reconstruct the three continuum majorants.',
    )
    args = parser.parse_args()
    if args.quick and args.all_heavy:
        parser.error('choose at most one of --quick and --all-heavy')
    checker = Checker()
    check_grid(checker, args.quick)
    for row in MAJORANTS:
        mask, k, num, _, constant, upper, *_ = row
        checker.check(f'root for mask {mask}', check_scalar(k, num, constant, upper))
        if args.all_heavy:
            checker.check(f'continuum for mask {mask}', check_majorant(*row))
    if not args.all_heavy:
        print('Continuum certificates require --all-heavy.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
