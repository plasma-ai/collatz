#!/usr/bin/env python3
"""Exact Fraction, flint.arb, and exhaustive C11 verification suite for L13745.

Verifies:
  1. Clause (a): C11 compilation of assets/band_verify.c (-std=c11 -O2 -Wall
     -Wextra -Werror) and exhaustive execution over all odd seeds in [3, 2^24),
     (2^24, 17*2^20), and (17*2^20, 23*2^20) in full mode (plus pure-Python
     extremal, boundary, strided-sample, and 12-step block checks in both modes).
  2. Clause (b): unimodular basis determinant, exact rational 2*atanh log
     enclosures, full all-denominator scan 1 <= k <= 14271, and 256-bit
     flint.arb cross-check excluding (19457, 12276), (20511, 12941), and
     (21565, 13606) while certifying (22619, 14271) as the first surviving cell.
  3. Clause (c): certified 18000-bit flint.arb 4748-term CF-8228 certificate,
     B_1/B_2 enclosures, monotonicity for d in {1, 2, 4}, L13505(b) tail > 2^8100,
     and all six unconditional DEN cutoffs (109.00, 0.52535, 0.000012201 and
     535.20, 12.6641, 0.0070904).
  4. Hostile/physical controls: 7 rational/signed cycles, L13737 ratio check,
     and (in full mode) exact balanced-exponent rational cycles at (21565, 13606)
     and (22619, 14271).
"""

from __future__ import annotations

import hashlib
import math
import pathlib
import shutil
import subprocess
import tempfile
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser


def ceil_frac(x: Fraction) -> int:
    """Return exact ceiling of a Fraction."""
    return -((-x.numerator) // x.denominator)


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


def shortcut_descent_below(seed: int, target: int) -> tuple[int, int, int]:
    """Replay shortcut T from seed until < target; return (steps, peak, blocks12)."""
    x = seed
    peak = seed
    steps = 0
    while x >= target:
        if x > peak:
            peak = x
        x = (3 * x + 1) // 2 if (x & 1) else (x // 2)
        steps += 1
    first_steps = steps
    while steps % 12 != 0 or x >= target:
        x = (3 * x + 1) // 2 if (x & 1) else (x // 2)
        steps += 1
    return first_steps, peak, steps // 12


def check_clause_a_band_descent(chk: Checker, quick: bool) -> None:
    """Verify C11 band_verify.c compilation, full execution, and Python samples."""
    c_src = pathlib.Path(__file__).resolve().parent / 'assets' / 'band_verify.c'
    exists_ok = c_src.is_file() and len(c_src.read_bytes()) > 0
    if exists_ok:
        digest_prefix = hashlib.sha256(c_src.read_bytes()).hexdigest()[:16]
        print(f'  [info] assets/band_verify.c sha256 prefix: {digest_prefix}')

    # Verify exact extremal seeds, boundaries, and strided sample in pure Python.
    cutoff = 1 << 24
    band_lo = 17 * (cutoff // 16)
    band_hi = 23 * (cutoff // 16)

    s_long, _, blk_long = shortcut_descent_below(20_638_335, cutoff)
    _, pk_band, _ = shortcut_descent_below(19_638_399, cutoff)
    s_gap_long, _, _ = shortcut_descent_below(17_392_879, cutoff)
    _, pk_gap, _ = shortcut_descent_below(16_786_431, cutoff)

    # Verify the 12-step affine block identity T^12(r + 2^12 a) = T^12(r) + 3^s a.
    block_formula_ok = True
    for r in (1, 3, 27, 4095):
        cur = r
        odd_cnt = 0
        for _ in range(12):
            if cur & 1:
                cur = (3 * cur + 1) // 2
                odd_cnt += 1
            else:
                cur //= 2
        for a in (1, 17, 4321):
            cur2 = r + (a << 12)
            for _ in range(12):
                cur2 = (3 * cur2 + 1) // 2 if (cur2 & 1) else (cur2 // 2)
            if cur2 != cur + (3**odd_cnt) * a:
                block_formula_ok = False

    # Strided pure-Python sample across lower gap and missing band.
    sample_seeds = (
        [cutoff + 1, band_lo - 1, band_lo + 1, band_hi - 1]
        + list(range(cutoff + 1, band_lo, 4096))
        + list(range(band_lo + 1, band_hi, 8192))
    )
    sample_ok = True
    for seed in sample_seeds:
        st, pk, blks = shortcut_descent_below(seed, cutoff)
        if seed > band_lo:
            if st > 292 or pk > 153_148_462_601_876 or blks > 26:
                sample_ok = False
        elif st > 216 or pk > 30_171_305_459_816:
            sample_ok = False

    chk.check(
        'Clause (a) pure-Python extremal seeds, 12-step affine block identity, and strided band/gap sample',
        exists_ok
        and s_long == 292
        and blk_long <= 26
        and pk_band == 153_148_462_601_876
        and s_gap_long == 216
        and pk_gap == 30_171_305_459_816
        and block_formula_ok
        and sample_ok,
    )

    cc = shutil.which('cc')
    if cc is None or not exists_ok:
        chk.check('Clause (a) C11 band_verify.c compile/run', False, 'cc or source missing')
        return

    with tempfile.TemporaryDirectory() as tmpdir:
        exe = pathlib.Path(tmpdir) / 'band_verify'
        comp = subprocess.run(  # noqa: S603
            [cc, '-std=c11', '-O2', '-Wall', '-Wextra', '-Werror', str(c_src), '-o', str(exe)],
            capture_output=True,
            text=True,
            check=False,
        )
        if quick:
            chk.check(
                'Clause (a) C11 band_verify.c clean compilation (-std=c11 -O2 -Wall -Wextra -Werror)',
                comp.returncode == 0,
                comp.stderr.strip(),
            )
            return
        if comp.returncode != 0:
            chk.check('Clause (a) C11 band_verify.c compile/run', False, comp.stderr.strip())
            return
        run = subprocess.run(  # noqa: S603
            [str(exe)],
            capture_output=True,
            text=True,
            check=False,
        )
        expected = (
            'base=8388607 gap=524288 gap_peak=30171305459816 gap_peak_seed=16786431 '
            'gap_longest=216 gap_longest_seed=17392879 band=3145728 '
            'peak=153148462601876 peak_seed=19638399 longest=292 '
            'longest_seed=20638335 max_blocks=26'
        )
        chk.check(
            'Clause (a) exhaustive C11 descent on [1, 23*2^20] (8,388,607 base + 524,288 gap + 3,145,728 band odd seeds)',
            run.returncode == 0 and run.stdout.strip() == expected,
            run.stdout.strip() or run.stderr.strip(),
        )


def check_clause_b_phase_cells(
    chk: Checker,
    ln2_pair: tuple[Fraction, Fraction],
    theta_pair: tuple[Fraction, Fraction],
) -> None:
    """Verify exact unimodular basis certificate, all-denominator scan, and 256-bit arb cross-check."""
    z = 1 << 24
    l2, h2 = ln2_pair
    low32, high32 = atanh_log(Fraction(1, 5))
    hole = Fraction(1) - Fraction(16, 17) + Fraction(16, 23)
    million = 10**6

    scan_ok = 14271 < 3 * z * l2
    records: list[tuple[int, int, int, int]] = []
    for k in range(1, 14272):
        p0 = ceil_frac(k * theta_pair[0])
        p1 = ceil_frac(k * theta_pair[1])
        if p0 != p1:
            scan_ok = False
            break
        p = p0
        if math.gcd(p, k) > 1:
            continue
        r0 = 3 * z * (Fraction(p - k, k) * l2 - high32)
        r1 = 3 * z * (Fraction(p - k, k) * h2 - low32)
        if r0 <= 0:
            scan_ok = False
            break
        if r0 >= 1:
            continue
        if r1 >= 1:
            scan_ok = False
            break
        a0 = (hole / 2 + Fraction(4 * k, 3 * z)) / h2 + Fraction(2, k)
        a1 = (hole / 2 + Fraction(4 * k, 3 * z)) / l2 + Fraction(2, k)
        if int(r1 * million) != int(r0 * million) or int(a1 * million) != int(a0 * million):
            scan_ok = False
            break
        if k < 14271:
            if not (r0 > a1):
                scan_ok = False
                break
        elif not (r1 < a0):
            scan_ok = False
            break
        records.append((p, k, int(r0 * million), int(a0 * million)))

    expected_records = [
        (19457, 12276, 969508, 545809),
        (20511, 12941, 749903, 545877),
        (21565, 13606, 551764, 545946),
        (22619, 14271, 372092, 546015),
    ]
    unimod_ok = (
        485 * 665 - 1054 * 306 == 1
        and 0 < 665 * theta_pair[0] - 1054 < 665 * theta_pair[1] - 1054 < Fraction(1, 15000)
        and 3 * z * l2 > 34_000_000
        and Fraction(14271) * (Fraction(665, 34_000_000) + Fraction(1, 15000)) < 2
        and Fraction(3703, 10000) + Fraction(4 * 14271, 3 * z * l2) + Fraction(2, 14271)
        < Fraction(372092, million)
    )

    # 256-bit flint.arb cross-check of the critical exclusion at (21565, 13606) and L3(iii) x_ub.
    ctx.prec = 256
    ln2_a = arb(2).log()
    ln3_a = arb(3).log()
    theta_a = ln3_a / ln2_a
    i_env = (arb(1) - arb(16) / arb(17) + arb(16) / arb(23)) / (arb(2) * ln2_a)
    r_13606 = arb(3 * z) * (arb(21565) * ln2_a - arb(13606) * ln3_a) / arb(13606)
    cap_13606 = i_env + arb(2) / arb(13606) + arb(4 * 13606) / (arb(3 * z) * ln2_a)
    x_ub_13606 = arb(13606) / (arb(3) * (arb(21565) - arb(13606) * theta_a) * ln2_a)
    arb_ok = (
        bool(r_13606 - cap_13606 > arb('0.005817'))
        and bool(x_ub_13606 > arb(30_406_456))
        and bool(x_ub_13606 < arb(30_406_457))
        and bool(x_ub_13606 > arb(24_117_248))
    )

    chk.check(
        'Clause (b) unimodular certificate, full 1 <= k <= 14271 rational scan, and 256-bit arb critical-gap/x_ub check',
        scan_ok and records == expected_records and unimod_ok and arb_ok,
    )


def check_clause_c_den_and_cf(
    chk: Checker,
    ln2_pair: tuple[Fraction, Fraction],
    theta_pair: tuple[Fraction, Fraction],
) -> None:
    """Verify 18000-bit CF-8228 certificate and all six unconditional DEN cutoffs."""
    # 1. Certified 18000-bit flint.arb CF-8228 certificate through q_4747 > 2^8192.
    ctx.prec = 18000
    theta_hi = arb(3).log() / arb(2).log()
    q_prev, q_curr = 1, 0
    cur_hi = theta_hi
    a_all: list[int] = []
    limit_q = 1 << 8192
    while q_curr <= limit_q:
        ai_fmpz = cur_hi.floor().unique_fmpz()
        if ai_fmpz is None:
            chk.check('Clause (c) certified 18000-bit CF-8228 expansion', False, 'ambiguous floor')
            return
        ai = int(ai_fmpz)
        a_all.append(ai)
        q_prev, q_curr = q_curr, ai * q_curr + q_prev
        cur_hi = arb(1) / (cur_hi - ai)
    max_a = max(a_all[1:])
    chk.check(
        f'Clause (c) certified 18000-bit CF-8228: {len(a_all)} terms, q_prev <= 2^8192 < q_curr, max a_r = {max_a}',
        len(a_all) == 4748 and q_prev <= limit_q < q_curr and max_a == 8228,
    )

    # 2. Exact rational DEN bounds for p_0 = 22619, eta = 0.99254.
    p = 22619
    eta = Fraction(99254, 100000)
    den_ok = True
    for branch, constant, powers, upper_ppm in [
        (1, 720, ['109.00', '0.52535', '0.000012201'], 207496923),
        (2, 16460, ['535.20', '12.6641', '0.0070904'], 42261921),
    ]:
        bnds: list[Fraction] = []
        for idx in (0, 1):
            th = theta_pair[1 - idx]
            if branch == 1:
                b_val = (
                    log2_bounds(Fraction(constant) * eta, ln2_pair)[idx]
                    + log2_bounds(Fraction(p), ln2_pair)[idx]
                    + Fraction(133, 10) * log2_bounds(Fraction(p) / th, ln2_pair)[idx]
                )
            else:
                b_val = log2_bounds(Fraction(constant) * eta / th, ln2_pair)[idx] + 2 * (
                    log2_bounds(Fraction(p), ln2_pair)[idx]
                )
            bnds.append(b_val)
        if not (ceil_frac(bnds[0] * 10**6) == ceil_frac(bnds[1] * 10**6) == upper_ppm):
            den_ok = False
        for d_pow, decimal_str in zip((1, 2, 4), powers):
            unit = Fraction(1, 10 ** len(decimal_str.split('.')[1]))
            dec_f = Fraction(decimal_str)
            if not (dec_f < p / (bnds[1] ** d_pow) <= p / (bnds[0] ** d_pow) < dec_f + unit):
                den_ok = False

    # Monotonicity and L13505(b) tail bound in 256-bit arb.
    ctx.prec = 256
    ln2_a = arb(2).log()
    theta_a = arb(3).log() / ln2_a
    eta_a = arb(99254) / arb(100000)
    p0_a = arb(22619)
    b1_a = (
        (arb(720) * eta_a).log() / ln2_a
        + p0_a.log() / ln2_a
        + (arb(133) / arb(10)) * ((p0_a / theta_a).log() / ln2_a)
    )
    b2_a = (arb(16460) * eta_a / theta_a).log() / ln2_a + arb(2) * (p0_a.log() / ln2_a)
    p_big = (arb(2) ** 8192) * theta_a
    b_big = (
        ((arb(2) ** 54) * ln2_a * eta_a).log() / ln2_a
        + p_big.log() / ln2_a
        + (arb(25) / arb(6)) * ((p_big / theta_a).log() / ln2_a)
    )
    mono_ok = (
        bool(b1_a > arb(4) * (arb(143) / arb(10)) / ln2_a)
        and bool(b2_a > arb(8) / ln2_a)
        and bool(b_big > arb(42000))
        and bool(b_big < arb(1 << 16))
        and bool(b_big > arb(4) * (arb(31) / arb(6)) / ln2_a)
        and bool(p_big / (b_big**4) > arb(2) ** 8100)
    )

    chk.check(
        'Clause (c) exact DEN cutoffs (109.00/0.52535/0.000012201 and 535.20/12.6641/0.0070904), monotonicity, and tail > 2^8100',
        den_ok and mono_ok,
    )


def check_controls(chk: Checker, ln2_pair: tuple[Fraction, Fraction], quick: bool) -> None:
    """Verify small rational/signed cycle controls, L13737 ratio, and mechanical cycles."""
    small_ok = True
    for n, q, sign, hits in [
        (5, 1, -1, 1),
        (17, 1, -1, 0),
        (19, 11, -1, 1),
        (23, 5, 1, 1),
        (187, 5, 1, 0),
        (3811, 29, 1, 0),
        (7, 25, 1, 0),
    ]:
        x = n
        vals: list[int] = []
        exps: list[int] = []
        while x not in vals:
            vals.append(x)
            t = 3 * x + sign * q
            e = (t & -t).bit_length() - 1
            exps.append(e)
            x = t >> e
        if x != n or sum(17 * min(vals) <= 16 * v <= 23 * min(vals) for v in vals) != hits:
            small_ok = False
        g = math.gcd(sum(exps), len(vals))
        p, k = sum(exps) // g, len(vals) // g
        total = Fraction(1 << sum(exps), 3 ** len(vals))
        bound = max(total, 1 / total) ** k
        for s, v in enumerate(vals):
            steps = 0
            for j in range(k + 1):
                target = vals[(s + j) % len(vals)]
                err = (Fraction(target, v) ** k) * (Fraction(2) ** (k * steps - j * p))
                if not (1 / bound <= err <= bound):
                    small_ok = False
                steps += exps[(s + j) % len(vals)]
        if hits == 0:
            scale = Fraction(min(vals), q)
            denom = 3 * scale - int(sign < 0)
            cap = (
                (Fraction(1) - Fraction(16, 17) + Fraction(16, 23)) / (2 * ln2_pair[1])
                + 4 * k / (denom * ln2_pair[1])
                + Fraction(2, k)
            )
            if not (sum(Fraction(min(vals), v) for v in vals) / len(vals) <= min(Fraction(1), cap)):
                small_ok = False

    ratio = Fraction(3**64, 1 << 101)
    minhead = 10 * (1 << 64) - 1
    l13737_ok = (
        Fraction(4, 3) < ratio < Fraction(11, 8)
        and ratio + ratio / minhead < Fraction(23, 16)
        and (ratio / 2) * (1 + Fraction(1, minhead)) < 1
        and (1 << 24) * (1 << 43) < minhead
    )
    chk.check(
        'Controls: 7 signed/rational cycle transport + band-hit checks and L13737 ratio check',
        small_ok and l13737_ok,
    )

    if quick:
        return

    mech_ok = True
    for p, k, expected_min, expected_hits in [
        (21565, 13606, 21_934_179, 1863),
        (22619, 14271, 32_525_517, 0),
    ]:
        marks = [i * p // k for i in range(k + 1)]
        q_den = (1 << p) - (3**k)
        n_num = 0
        for mark in marks[:-1]:
            n_num = 3 * n_num + (1 << mark)
        if math.gcd(n_num, q_den) != 1:
            mech_ok = False
            break
        x = n_num
        small = n_num
        count = 0
        lo_cmp = 17 * (q_den << 20)
        hi_cmp = 23 * (q_den << 20)
        for i in range(k):
            if x < small:
                small = x
            if lo_cmp <= x <= hi_cmp:
                count += 1
            for h in range(marks[i + 1] - marks[i]):
                v = x + q_den
                if v < q_den * (v & -v) or ((x & 1) == 1) != (h == 0):
                    mech_ok = False
                x = (3 * x + q_den) // 2 if h == 0 else (x // 2)
        if x != n_num or small // q_den != expected_min or count != expected_hits:
            mech_ok = False

    chk.check(
        'Controls (full): mechanical balanced-exponent rational cycles at (21565, 13606) [1,863 hits] and (22619, 14271) [0 hits]',
        mech_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13745 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13745: exhaustive [1, 23*2^20] descent, non-local phase floor k >= 14271, and DEN upgrade.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13745 checks [{"quick" if quick else "full"}]')

    ln2_pair = atanh_log(Fraction(1, 3))
    theta_pair = log2_bounds(Fraction(3), ln2_pair)

    check_clause_a_band_descent(chk, quick=quick)
    check_clause_b_phase_cells(chk, ln2_pair, theta_pair)
    check_clause_c_den_and_cf(chk, ln2_pair, theta_pair)
    check_controls(chk, ln2_pair, quick=quick)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
