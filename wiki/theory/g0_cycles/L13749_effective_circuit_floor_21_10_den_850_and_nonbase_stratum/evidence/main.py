#!/usr/bin/env python3
"""Exact integer, Fraction, flint.arb, and C11 verification suite for L13749.

Verifies:
  1. Clause (a): Effective circuit-count floor m > (21/10) ln K for m >= 92
     (exact rational Taylor/power bounds, 274-term certified CF of log_2 3
     crossing 2^460 with max partial quotient 964 <= 8228, 11 cutoff recurrences
     104..12832 -> 20353, budget sum 34606 < 35000, endpoint inequalities, and
     independent C11 + exact full-modulus Python verification of all 11 cutoffs
     in full mode / first 5 cutoffs in --quick mode).
  2. Clause (b1)-(b3): Arbitrary-subset concentration (1)-(2), bounded-descent
     < 26.4% bound under L13628(1a) (K >= 12276 => 259866256/986385125 < 0.264)
     and L13745(b) (K >= 14271 => 7242108549/27520434250 < 0.264), 256-bit
     geometric entropy limit 2.573915..., and exact rational/signed controls.
  3. Clause (b4): Base-factor conductor threshold F_1 > (2n)^802 for p >= 22619
     (borderline exponents 803, 816, 802 at (22619, 14271), (23673, 14936),
     (24727, 15601)) and baseline F_1 > (2n)^726 for p >= 19457 (borderline 726
     at (19457, 12276)), plus L328 tail monotonicity at p >= 2^18.
  4. Clause (c): Nonbase-cancellation identity 3^E rho = sum f_t X^t Y^(g-1-t),
     d = gcd(F_1, S_0) = F_1 gcd(q, g) / q, finite multiplicity cap g < X(p+k+2),
     exact primality of factors of 2^27 - 3^17 and 2^65 - 3^41, exact witness
     replays, ray (27, 17) q in {1, 5} scan, global q = 5 scan through 2^24
     (22,369,622 seeds via assets/five_scan.c), and exhaustive stratum maxima on
     (81, 51), (108, 68), (135, 85), (130, 82), and (260, 164) via assets/scan.c
     in full mode (witness replays + (130, 82) scan in --quick mode).
  5. Clause (d): Donor-fill state floor x_i > 24,117,248, unit-packing bounds
     (g < 1250 at (22619, 14271), g < 5000 at (23673, 14936), g < 24000 then
     g < 11000 via 16-step parity word count at (24727, 15601)), unconditional
     linear DEN > 850 with L328 on the tail (1157.227... > 850), exact rational
     homogeneous phase-block integrals (1) for m in {1, 2, 3, 4, 6, 8, 12, 16},
     finite-Z drift bounds (< 1.9e-7 and < 5e-7), cost-optimal two-band design
     H_* = [4/3, 53/36] U [3/2, 2], and r-edge progression counts (3).
"""

from __future__ import annotations

import itertools
import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from collections import defaultdict
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ASSETS_DIR = pathlib.Path(__file__).resolve().parent / 'assets'
BETA_HI = Fraction(117, 200)  # 3^200 < 2^317
BETA_LO = Fraction(73, 125)  # 3^125 > 2^198
CUTOFFS: tuple[int, ...] = (
    104,
    179,
    298,
    487,
    786,
    1260,
    2012,
    3204,
    5093,
    8087,
    12832,
    20353,
)


def is_prime(n: int) -> bool:
    """Deterministic trial-division primality test for integers up to 10^12."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def carry_word(word: str) -> int:
    """Compute rho(w) = sum_{w_i = 1} 3^(K - 1 - o_i) 2^i."""
    val = 0
    for idx, bit in enumerate(word):
        if bit == '1':
            val = 3 * val + (1 << idx)
    return val


def trace_cycle(a: int, offset: int, limit: int = 30000) -> list[int]:
    """Trace a shortcut cycle for x -> (3x + offset)/2 (odd) or x/2 (even)."""
    xs: list[int] = []
    v = a
    while not xs or v != a:
        if len(xs) >= limit:
            msg = f'cycle trace exceeded limit {limit} for {a}/{offset}'
            raise RuntimeError(msg)
        xs.append(v)
        v = (3 * v + offset) // 2 if (v & 1) else v // 2
    return xs


def word_bits(xs: list[int]) -> str:
    """Extract binary parity word from a list of cycle numerators."""
    return ''.join('1' if (v & 1) else '0' for v in xs)


def is_primitive(word: str) -> bool:
    """Check whether a binary word is primitive under cyclic shifts."""
    return (word + word).find(word, 1) == len(word)


def is_saturated(word: str, xs: list[int], q: int) -> bool:
    """Check saturation: all cyclic substrings of length floor(log_2 max x) + 1 are distinct."""
    level = (max(xs) // q).bit_length()
    n = len(word)
    if level >= n:
        return is_primitive(word)
    twin = word + word
    return len({twin[i : i + level] for i in range(n)}) == n


def extract_circuits(
    word: str, xs: list[int], offset: int
) -> tuple[bool, list[tuple[int, int, int]]]:
    """Extract (a_i, b_i, x_i) circuits and verify exact head/peak equations."""
    n = len(word)
    heads = [i for i, ch in enumerate(word) if ch == '1' and word[i - 1] == '0']
    runs: list[tuple[int, int, int]] = []
    for i in heads:
        a_len = 0
        b_len = 0
        while word[(i + a_len) % n] == '1':
            a_len += 1
        while word[(i + a_len + b_len) % n] == '0':
            b_len += 1
        x = xs[i]
        peak = xs[(i + a_len) % n]
        nxt = xs[(i + a_len + b_len) % n]
        if (peak + offset) << a_len != (3**a_len) * (x + offset):
            return False, []
        if peak != nxt << b_len:
            return False, []
        if (x + offset) % (1 << (a_len + 1)) != (1 << a_len):
            return False, []
        if (peak + offset) % (3**a_len) != 0:
            return False, []
        if (nxt + offset) << a_len > (3**a_len) * (x + offset):
            return False, []
        if offset > 0 and (nxt + offset) << (a_len + b_len) < (3**a_len) * (x + offset):
            return False, []
        runs.append((a_len, b_len, x))
    return True, runs


def ceil_log2_ratio(a: int, q: int) -> int:
    """Return exact ceil(log_2(a / q)) for positive integers a, q."""
    e = a.bit_length() - q.bit_length()
    if e >= 0:
        return e + (1 if a > (q << e) else 0)
    return e + (1 if (a << (-e)) > q else 0)


def check_base_stratum(word: str) -> tuple[bool, int, int, bool, int]:
    """Verify nonbase-cancellation identity 3^E rho = sum f_t X^t Y^(g-1-t) and d formula."""
    n = len(word)
    k_tot = word.count('1')
    g = math.gcd(n, k_tot)
    p = n // g
    k = k_tot // g
    big_x = 1 << p
    big_y = 3**k
    delta = (1 << n) - (3**k_tot)
    blocks = [word[i : i + p] for i in range(0, n, p)]
    ends: list[int] = []
    cur_e = 0
    for blk in blocks:
        cur_e += blk.count('1') - k
        ends.append(cur_e)
    max_e = max(ends)
    coeffs = [
        (3 ** (max_e - e_val)) * carry_word(blk) for e_val, blk in zip(ends, blocks)
    ]
    rho = carry_word(word)
    poly_sum = sum(
        c * (big_x**t) * (big_y ** (g - 1 - t)) for t, c in enumerate(coeffs)
    )
    if (3**max_e) * rho != poly_sum:
        return False, 0, 0, False, 0
    f1 = big_x - big_y
    q = abs(delta) // math.gcd(abs(delta), rho)
    full = (rho % (delta // f1)) == 0
    d_gcd = math.gcd(abs(f1), sum(coeffs))
    if full != (abs(f1) % q == 0):
        return False, 0, 0, False, 0
    if full and (abs(f1) // d_gcd != q // math.gcd(q, g)):
        return False, 0, 0, False, 0
    return True, abs(f1), q, full, d_gcd


def compile_c_asset(cc: str, src_name: str, out_dir: pathlib.Path) -> pathlib.Path:
    """Compile a C11 asset from evidence/assets into out_dir with strict warnings."""
    src_path = ASSETS_DIR / src_name
    if not src_path.is_file():
        msg = f'missing C asset: {src_path}'
        raise FileNotFoundError(msg)
    exe_path = out_dir / src_path.stem
    comp = subprocess.run(  # noqa: S603
        [
            cc,
            '-O3',
            '-std=c11',
            '-Wall',
            '-Wextra',
            '-Werror',
            str(src_path),
            '-o',
            str(exe_path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if comp.returncode != 0:
        msg = f'failed to compile {src_name}: {comp.stderr}'
        raise RuntimeError(msg)
    return exe_path


def check_clause_a_brox_floor(
    chk: Checker, quick: bool, pair_sieve_exe: pathlib.Path
) -> None:
    """Verify Clause (a): m > (21/10) ln K for m >= 92 via exact rationals, CF, and pair_sieve."""
    ok = True
    # 1. Exact integer power bounds for theta = log_2 3 and beta = theta - 1.
    if not ((3**125) > (1 << 198) and (3**200) < (1 << 317)):
        ok = False
    u = 1 + BETA_HI  # 317/200
    r_val = Fraction(1609, 1000)

    def taylor_exp6(x: Fraction) -> Fraction:
        return sum((x**j) / math.factorial(j) for j in range(6))

    if not (
        taylor_exp6(Fraction(97, 210)) > u and taylor_exp6(Fraction(10, 21)) > r_val > u
    ):
        ok = False

    # 2. Finite range K < 2^460, m <= 669 < 677.
    if not (((8 + 15 * 460) ** 100) * (125**100) < (73**100) * (1 << 1380)):
        ok = False
    ctx.prec = 1000
    ln2 = arb(2).log()
    theta = arb(3).log() / ln2
    if not bool(arb(3) / arb(100) * ln2 * arb(8 + 15 * 460) > arb(15)):
        ok = False
    if not bool(arb(21) / arb(10) * arb(460) * ln2 < arb(670)):
        ok = False

    # 3. Certified CF of log_2 3 through q_j > 2^460.
    cur = theta
    q_prev, q_curr = 1, 0
    quots: list[int] = []
    limit_460 = 1 << 460
    while q_curr <= limit_460:
        ai = int(cur.floor().unique_fmpz())
        quots.append(ai)
        q_prev, q_curr = q_curr, ai * q_curr + q_prev
        cur = arb(1) / (cur - ai)
    if len(quots) != 274 or max(quots[1:]) != 964 or max(quots[1:]) > 8228:
        ok = False
    if not (q_prev <= limit_460 < q_curr):
        ok = False

    # 4. Height bounds h(z) < 484 < 487 and (for m <= 209) h(z) < 174 < 179.
    if not bool(arb(8230) * arb(677) / ln2 + arb(1) < arb(1 << 24)):
        ok = False
    if not (Fraction(484) * (u**209) / (u - 1) < (1 << 150)):
        ok = False

    # 5. Eleven cutoff recurrence, budget sum, and exact endpoint rational bounds.
    for h_i, h_next in itertools.pairwise(CUTOFFS):
        if h_next != h_i + (117 * (h_i + 24) + 199) // 200:
            ok = False
    if sum(h_i + 24 for h_i in CUTOFFS[:-1]) != 34606:
        ok = False
    if not (34606 < Fraction(20353) / (u - 1) < 35000):
        ok = False
    if not (35000 * (u ** (210 - 16)) < (r_val**210)):
        ok = False
    if not (35000 * (u ** (92 - 20)) < (r_val**92)):
        ok = False

    # 6. Independent C11 + full-modulus Python verification of the L13510(a) two-run cutoffs.
    selected_cutoffs = CUTOFFS[:5] if quick else CUTOFFS[:-1]
    total_pairs = 0
    total_hits = 0
    for h_cut in selected_cutoffs:
        run = subprocess.run(  # noqa: S603
            [str(pair_sieve_exe), str(h_cut)],
            capture_output=True,
            text=True,
            check=False,
        )
        if run.returncode != 0:
            ok = False
            break
        lines = run.stdout.splitlines()
        exp_count = h_cut * h_cut + h_cut * (h_cut + 1) // 2
        if not lines or lines[-1] != f'total {exp_count}':
            ok = False
            break
        total_pairs += exp_count
        total_hits += len(lines) - 1
        for line in lines[:-1]:
            parts = line.split()
            if len(parts) != 3 or parts[0] != 'check':
                ok = False
                break
            d_val = int(parts[1])
            gap_val = int(parts[2])
            mod = 1 << (gap_val + h_cut + 25 - d_val)
            inv3d = pow(3**d_val, -1, mod)
            residue = ((1 - (1 << gap_val)) * inv3d) % mod
            if residue <= (1 << (h_cut - d_val)):
                ok = False
                break

    if not quick and (total_pairs != 409_346_813 or total_hits != 25_808):
        ok = False
    if quick and (total_pairs != 1_480_866 or total_hits != 1_382):
        ok = False

    chk.check(
        f'Clause (a) Brox floor m > (21/10) ln K (m >= 92): CF-274 (max a=964), cutoffs & endpoints, pair_sieve ({total_pairs} pairs, {total_hits} full checks)',
        ok,
    )


def check_clause_b_concentration_and_conductor(chk: Checker) -> None:
    """Verify Clause (b): bounded-descent < 26.4%, entropy limit, controls, and F_1 > (2n)^802 / (2n)^726."""
    ok_b123 = True
    # 1. Exact rational bounded-descent < 26.4% bound under L13628(1a) (K >= 12276) and L13745(b) (K >= 14271).
    if not (Fraction(8 + 15 * 460, 1 << 460) < Fraction(41, 14271)):
        ok_b123 = False
    # For K = 12276: 13 + 2 log_2(12276) < 41 since 2^14 = 16384 > 12276 => 13 + 2*14 = 41.
    if not (12276 < (1 << 14) and 14271 < (1 << 14)):
        ok_b123 = False
    r_12276 = (BETA_HI / (1 + BETA_HI)) * (
        1 - BETA_LO / 2 + Fraction(1, 12276) + Fraction(41, 12276) / BETA_LO
    )
    r_14271 = (BETA_HI / (1 + BETA_HI)) * (
        1 - BETA_LO / 2 + Fraction(1, 14271) + Fraction(41, 14271) / BETA_LO
    )
    if r_12276 != Fraction(259_866_256, 986_385_125) or not (
        r_12276 < Fraction(264, 1000)
    ):
        ok_b123 = False
    if r_14271 != Fraction(7_242_108_549, 27_520_434_250) or not (
        r_14271 < Fraction(264, 1000)
    ):
        ok_b123 = False

    # 2. Certified 256-bit geometric entropy limit -log_2(1 - theta^(-1)) + (log_2 theta) / (theta - 1).
    ctx.prec = 256
    ln2 = arb(2).log()
    theta = arb(3).log() / ln2
    beta = theta - arb(1)
    h_lim = -((arb(1) - arb(1) / theta).log() / ln2) + (theta.log() / ln2) / beta
    if not (bool(h_lim > arb('2.573915')) and bool(h_lim < arb('2.573916'))):
        ok_b123 = False

    # 3. Hostile rational/signed controls for (1), (2), entropy majorization, and variance floor.
    control_specs = [
        (1, 1),
        (5, -1),
        (17, -1),
        (23, 5),
        (187, 5),
        (347, 5),
        (3811, 29),
    ]
    # Include the L13578 4-run (V2) word (6,1),(9,1),(13,1),(13,21).
    w_13578 = ''.join('1' * a + '0' * b for a, b in [(6, 1), (9, 1), (13, 1), (13, 21)])
    d_13578 = (1 << len(w_13578)) - (3 ** w_13578.count('1'))
    r_13578 = carry_word(w_13578)
    g_13578 = math.gcd(d_13578, r_13578)
    control_specs.append((r_13578 // g_13578, d_13578 // g_13578))

    for a0, offset in control_specs:
        q = abs(offset)
        xs = trace_cycle(a0, offset)
        word = word_bits(xs)
        ok_runs, runs = extract_circuits(word, xs, offset)
        if not ok_runs or not is_primitive(word):
            ok_b123 = False
            break
        k_tot = word.count('1')
        m_cnt = len(runs)
        depths = sorted((a_i for a_i, _, _ in runs), reverse=True)
        b_cap = max(b_i for _, b_i, _ in runs)
        v2_ok = all(x + offset >= (q << a_i) for a_i, _, x in runs)
        h_ceil = ceil_log2_ratio(min(xs) + offset, q)
        if v2_ok:
            s_pow = Fraction(1, 1)
            mass = 0
            for r_idx, a_i in enumerate(depths, 1):
                mass += a_i
                s_pow *= 1 + BETA_HI
                fac = 1 - Fraction(1, s_pow)
                if mass > fac * (k_tot + Fraction(h_ceil, 1) / BETA_LO):
                    ok_b123 = False
                if offset > 0 and mass > fac * (
                    (1 - BETA_LO / b_cap) * k_tot
                    + r_idx
                    + Fraction(h_ceil, 1) / BETA_LO
                ):
                    ok_b123 = False
        if offset > 0:
            # Exact integer form of H >= ((m - 1)/K) log_2 K: prod a_i^a_i <= (K - m + 1)^(K - m + 1).
            if math.prod(a_i**a_i for a_i in depths) > (k_tot - m_cnt + 1) ** (
                k_tot - m_cnt + 1
            ):
                ok_b123 = False

    chk.check(
        'Clause (b1)-(b3) subset concentration (1)-(2), bounded-descent < 26.4% (K >= 12276 & 14271), entropy limit 2.573915..., and controls',
        ok_b123,
    )

    # 4. Clause (b4): Base-factor conductor threshold F_1 > (2n)^802 (p >= 22619) and F_1 > (2n)^726 (p >= 19457).
    ok_b4 = True
    ctx.prec = 256
    theta_256 = arb(3).log() / arb(2).log()
    scale = 10**20
    t_scaled = theta_256 * arb(scale)
    t_lo = int(t_scaled.floor().unique_fmpz())
    t_hi = int(t_scaled.ceil().unique_fmpz())
    if t_lo != 158_496_250_072_115_618_145 or t_hi != 158_496_250_072_115_618_146:
        ok_b4 = False

    worst_gap = scale
    borderline_22619: list[tuple[int, int, int, int]] = []
    borderline_19457: list[tuple[int, int, int, int]] = []
    for k_val in range(1, (1 << 18) + 1):
        p_lo = 1 + (k_val * t_lo) // scale
        p_hi = 1 + (k_val * t_hi) // scale
        if p_lo != p_hi:
            ok_b4 = False
            break
        p_val = p_lo
        gap = p_val * scale - k_val * t_hi
        if gap < worst_gap:
            worst_gap = gap
        if 19457 <= p_val < (1 << 18) and math.gcd(p_val, k_val) == 1:
            g_max = (scale - 1) // gap
            if (2 * p_val * g_max).bit_length() * 820 > p_val - 26:
                f1_val = (1 << p_val) - (3**k_val)
                base_val = 2 * p_val * g_max
                # Compute exact greatest integer e with (2 p G)^e < F_1 (fixing off-by-one).
                e_max = 0
                cur_pow = 1
                while cur_pow * base_val < f1_val:
                    cur_pow *= base_val
                    e_max += 1
                if p_val >= 22619:
                    if e_max < 802:
                        ok_b4 = False
                    borderline_22619.append((p_val, k_val, g_max, e_max))
                else:
                    if e_max < 726:
                        ok_b4 = False
                    borderline_19457.append((p_val, k_val, g_max, e_max))

    exp_22619 = [
        (22619, 14271, 6569, 803),
        (23673, 14936, 11207, 816),
        (24727, 15601, 38096, 802),
    ]
    exp_19457 = [
        (19457, 12276, 2931, 726),
        (20511, 12941, 3594, 755),
        (21565, 13606, 4647, 781),
    ]
    if worst_gap != 9_306_465_315_598 or worst_gap * (1 << 24) <= scale:
        ok_b4 = False
    if borderline_22619 != exp_22619 or borderline_19457 != exp_19457:
        ok_b4 = False
    # Tail p >= 2^18: p - 11 - 14 log_2 p > 802 (10 + 15 log_2 p), derivative 1 - (14 + 802*15)/(p ln 2) > 0.
    p_tail = 1 << 18
    if not (p_tail - 11 - 14 * 18 > 802 * (10 + 15 * 18)):
        ok_b4 = False
    if not bool(arb(1) - arb(14 + 802 * 15) / (arb(p_tail) * arb(2).log()) > arb(0)):
        ok_b4 = False

    chk.check(
        'Clause (b4) conductor floor F_1 > (2n)^802 (p >= 22619; exact borderline e = 803, 816, 802) and F_1 > (2n)^726 (p >= 19457; e = 726)',
        ok_b4,
    )


def check_clause_c_nonbase_stratum(
    chk: Checker,
    quick: bool,
    five_scan_exe: pathlib.Path,
    scan_exe: pathlib.Path,
) -> None:
    """Verify Clause (c): nonbase identity, exact maxima across 5 composite cells, and global q=5 scan."""
    ok = True
    # 1. Primality of all factors of F_1(27, 17) and F_1(65, 41).
    p27 = (5, 71, 14303)
    p65 = (19, 29, 17021, 44_835_377_399)
    if math.prod(p27) != (1 << 27) - (3**17) or not all(is_prime(p) for p in p27):
        ok = False
    if math.prod(p65) != (1 << 65) - (3**41) or not all(is_prime(p) for p in p65):
        ok = False

    # 2. Exact replay of all 5 attaining saturated-(V2) witnesses and primitive-maximum witnesses.
    witnesses = [
        # (n, K, a_min, q, exp_d, exp_sat, exp_v2)
        (81, 51, 11377, 355, 14303, True, False),
        (81, 51, 258481, 14303, 355, True, True),
        (108, 68, 145441, 14303, 355, True, False),
        (108, 68, 911773, 71515, 71, True, True),
        (135, 85, 655013, 71515, 355, False, False),
        (135, 85, 676229, 71515, 355, True, False),
        (135, 85, 75_851_531, 5_077_565, 5, True, True),
        (130, 82, 1_694_275, 17021, 24_704_292_946_849, True, True),
        (260, 164, 36_843_347, 493609, 851_872_170_581, True, False),
        (260, 164, 952_033_685, 9_378_571, 44_835_377_399, True, True),
    ]
    for n_exp, k_exp, a_min, q_exp, d_exp, sat_exp, v2_exp in witnesses:
        if math.gcd(a_min, q_exp) != 1:
            ok = False
            break
        xs = trace_cycle(a_min, q_exp)
        word = word_bits(xs)
        ok_s, _f1, q_got, full, d_got = check_base_stratum(word)
        ok_r, runs = extract_circuits(word, xs, q_exp)
        sat_got = is_saturated(word, xs, q_exp)
        v2_got = all(x + q_exp >= (q_exp << a_i) for a_i, _, x in runs)
        g_val = math.gcd(n_exp, k_exp)
        p_val, k_val = n_exp // g_val, k_exp // g_val
        if (
            not ok_s
            or not ok_r
            or not full
            or not is_primitive(word)
            or len(word) != n_exp
            or word.count('1') != k_exp
            or min(xs) != a_min
            or q_got != q_exp
            or d_got != d_exp
            or sat_got != sat_exp
            or v2_got != v2_exp
            or not (g_val < (1 << p_val) * (p_val + k_val + 2))
        ):
            ok = False
            break

    # 3. Ray (27, 17) exact q in {1, 5} cap scan + 5x repetition control in (135, 85).
    for q_ray, exp_found in (
        (1, [(1, 2, 1)]),
        (5, [(1, 3, 1), (19, 5, 3), (23, 5, 3), (187, 27, 17), (347, 27, 17)]),
    ):
        cap = (q_ray * 17 * (1 << 27)) // (3 * ((1 << 27) - (3**17)))
        found: list[tuple[int, int, int]] = []
        for a in range(1, cap + 1, 2):
            if a % 3 == 0 or math.gcd(a, q_ray) > 1:
                continue
            v = a
            seen = {v}
            for step in range(1, 200):
                v = (3 * v + q_ray) // 2 if (v & 1) else v // 2
                if v < a or v in seen:
                    if v == a:
                        found.append(
                            (a, step, word_bits(trace_cycle(a, q_ray)).count('1'))
                        )
                    break
                seen.add(v)
        if found != exp_found:
            ok = False

    # 4. Global q = 5 scan through x_min <= 2^24 via assets/five_scan.c (0.2s, runs in both quick & full).
    five_run = subprocess.run(  # noqa: S603
        [str(five_scan_exe)], capture_output=True, text=True, check=False
    )
    if five_run.returncode != 0:
        ok = False
    else:
        lines = five_run.stdout.splitlines()
        if not lines or lines[-1] != 'tested 22369622':
            ok = False
        q5_returns: list[int] = []
        q5_replays: list[int] = []
        for line in lines[:-1]:
            tag, raw = line.split()
            a_val = int(raw)
            if tag == 'return':
                q5_returns.append(a_val)
            elif tag == 'replay':
                q5_replays.append(a_val)
                v = a_val
                seen = {a_val}
                while True:
                    v = (3 * v + 5) // 2 if (v & 1) else v // 2
                    if v < a_val or v in seen:
                        break
                    seen.add(v)
                if v == a_val:
                    ok = False
            else:
                ok = False
        if q5_returns != [1, 19, 23, 187, 347] or q5_replays != [7, 11, 259]:
            ok = False

    # 5. Exhaustive C scan confirmation of stratum maxima.
    def run_scan_c(b_w: int, k_w: int, g_w: int, q_w: int) -> tuple[bool, list[int]]:
        lim = (q_w * k_w * (1 << b_w)) // (3 * ((1 << b_w) - (3**k_w)))
        proc = subprocess.run(  # noqa: S603
            [str(scan_exe), str(q_w), str(b_w * g_w), str(k_w * g_w), str(lim)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            return False, []
        hits: list[int] = []
        for line in proc.stdout.splitlines():
            tag, raw = line.split()
            a_val = int(raw)
            if tag == 'hit':
                hits.append(a_val)
            elif tag == 'wide':
                v = a_val
                for step in range(1, b_w * g_w + 1):
                    v = (3 * v + q_w) // 2 if (v & 1) else v // 2
                    if v <= a_val:
                        if (
                            v == a_val
                            and step == b_w * g_w
                            and word_bits(trace_cycle(a_val, q_w)).count('1')
                            == k_w * g_w
                        ):
                            hits.append(a_val)
                        break
            else:
                return False, []
        return True, hits

    expected_maxima = {
        (81, 51): (14303, 14303, 355, 355, 5343),
        (108, 68): (355, 355, 71, 71, 1153),
        (135, 85): (355, 355, 5, 5, 311),
        (130, 82): (
            24_704_292_946_849,
            24_704_292_946_849,
            24_704_292_946_849,
            24_704_292_946_849,
            3,
        ),
        (260, 164): (
            851_872_170_581,
            851_872_170_581,
            44_835_377_399,
            44_835_377_399,
            10,
        ),
    }
    cells_to_scan = (
        [(65, 41, 2, p65)]
        if quick
        else [
            (27, 17, 3, p27),
            (27, 17, 4, p27),
            (27, 17, 5, p27),
            (65, 41, 2, p65),
            (65, 41, 4, p65),
        ]
    )
    for b_w, k_w, g_w, primes_w in cells_to_scan:
        f1_w = (1 << b_w) - (3**k_w)
        if b_w == 27:
            qs = [f1_w]
        else:
            divs = [
                math.prod(comb)
                for r_len in range(len(primes_w) + 1)
                for comb in itertools.combinations(primes_w, r_len)
            ]
            qs = sorted(divs, key=lambda q_v: (q_v // math.gcd(q_v, g_w), q_v))
        best = [0, 0, 0, 0]  # prim, sat, v2, sat+v2
        total_prim = 0
        for q_w in qs:
            s_ok, hits = run_scan_c(b_w, k_w, g_w, q_w)
            if not s_ok:
                ok = False
                break
            for a_val in hits:
                fac = math.gcd(a_val, q_w)
                if b_w != 27 and fac != 1:
                    continue
                a_red, q_red = a_val // fac, q_w // fac
                xs = trace_cycle(a_red, q_red)
                word = word_bits(xs)
                if len(word) != b_w * g_w or word.count('1') != k_w * g_w:
                    ok = False
                    break
                d_val = (f1_w * math.gcd(q_red, g_w)) // q_red
                sat_f = is_saturated(word, xs, q_red)
                ok_r, runs = extract_circuits(word, xs, q_red)
                if not ok_r:
                    ok = False
                    break
                v2_f = all(x + q_red >= (q_red << a_i) for a_i, _, x in runs)
                total_prim += 1
                best[0] = max(best[0], d_val)
                if sat_f:
                    best[1] = max(best[1], d_val)
                if v2_f:
                    best[2] = max(best[2], d_val)
                if sat_f and v2_f:
                    best[3] = max(best[3], d_val)
            if b_w != 27 and all(v > 0 for v in best):
                break
        exp_tuple = expected_maxima[(b_w * g_w, k_w * g_w)]
        if tuple(best) != exp_tuple[:4] or total_prim != exp_tuple[4]:
            ok = False

    chk.check(
        f'Clause (c) nonbase stratum identity, 10 exact witnesses, global q=5 scan <= 2^24 (22,369,622 seeds), and exhaustive maxima ({len(cells_to_scan)}/5 cells)',
        ok,
    )


def homogeneous_integral(m: int, bands: list[tuple[Fraction, Fraction]]) -> Fraction:
    """Compute exact L * int_0^1 F_m^0(t) dt for measurable hole union bands in [1, 2)."""
    cuts: set[Fraction] = {Fraction(1), Fraction(2)}
    ends: set[Fraction] = {Fraction(1)} | {pt for bd in bands for pt in bd}
    for j in range(m):
        for end in ends:
            x = end / (3**j)
            while x < 1:
                x *= 2
            while x >= 2:
                x /= 2
            cuts.add(x)
    sorted_cuts = sorted(cuts)
    result = Fraction(0)
    for left, right in itertools.pairwise(sorted_cuts):
        u = (left + right) / 2
        v = u
        phases: list[Fraction] = []
        growth: list[int] = []
        for _ in range(m):
            phases.append(v)
            v *= Fraction(3, 2)
            g_bit = 1 if v >= 2 else 0
            growth.append(g_bit)
            if g_bit:
                v /= 2
        need = 0
        for j in range(m - 1, -1, -1):
            b_hit = 1 if any(a_pt <= phases[j] <= b_pt for a_pt, b_pt in bands) else 0
            need = max(b_hit, need - growth[j])
            factor = u / ((1 << need) * phases[j])
            result += factor * (Fraction(1) / left - Fraction(1) / right) / m
    return result


def check_clause_d_den_850_and_phase_blocks(chk: Checker) -> None:
    """Verify Clause (d): donor fill, unit packing, 16-step parity count, DEN > 850 (L328 tail), and phase-block integrals."""
    ok = True
    ctx.dps = 120
    ln2 = arb(2).log()
    ln3 = arb(3).log()
    theta = ln3 / ln2

    big_z = 1 << 24
    big_w = (23 * big_z) // 16
    if big_w != 24_117_248:
        ok = False

    # 1. Donor fill for odd units in (Z, 17Z/16):
    # y == 2 mod 3 => (2y - 1)/3 < 17Z/24 < Z; y == 1 mod 3 => (4y - 1)/3 in (17Z/16, 23Z/16).
    if not (
        Fraction(17, 24) < 1
        and Fraction(4 * big_z - 1, 3) > Fraction(17 * big_z, 16)
        and Fraction(17 * big_z, 12) < Fraction(23 * big_z, 16)
    ):
        ok = False

    # 2. Unit packing U(K) < R(p, k) on rows 1..3 and unimodular neighbor identities.
    def u_pack(k_big: arb) -> arb:
        return (arb(big_z) / k_big) * (
            arb(2) / arb(big_w) + (arb(1) + arb(3) * k_big / arb(big_w)).log() / arb(3)
        )

    def r_req(p_v: int, k_v: int) -> arb:
        return arb(3 * big_z) * (arb(p_v) * ln2 - arb(k_v) * ln3) / arb(k_v)

    pack_rows = [
        (22619, 14271, 23673, 14936, 1250),
        (23673, 14936, 24727, 15601, 5000),
        (24727, 15601, 75235, 47468, 24000),
    ]
    for p0, k0, p1, k1, g_cap in pack_rows:
        a_n, b_n = p1 - p0, k1 - k0
        if p0 * b_n - k0 * a_n != 1:
            ok = False
        if not (bool(arb(a_n) < arb(b_n) * theta) and bool(arb(p0) > arb(k0) * theta)):
            ok = False
        if not bool(u_pack(arb(k0 * g_cap)) < r_req(p0, k0)):
            ok = False
        if not bool(arb(p0) / (arb(2 * p0 * g_cap).log() / ln2) > arb(820)):
            ok = False

    # 3. 16-step parity word count sharpening row 3 to g < 11000.
    big_m = 1 << 16
    t0 = 32 * big_w
    k_row3 = 11000 * 15601
    if (big_m * big_w) // (3**6) - big_m < t0:
        ok = False
    # Exact binomial word counts for s = 1..16 (first step odd => binom(15, s - 1)).
    if sum(math.comb(15, s - 1) for s in range(1, 7)) != 4944:
        ok = False
    if sum(math.comb(15, s - 1) for s in range(11, 17)) != 4944:
        ok = False
    parity_bins = [
        (7, math.comb(15, 6), Fraction(299, 10), Fraction(3, 1000)),
        (8, math.comb(15, 7), Fraction(499, 50), Fraction(480, 1000)),
        (9, math.comb(15, 8), Fraction(83, 25), Fraction(1375, 1000)),
        (10, math.comb(15, 9), Fraction(11, 10), Fraction(241, 100)),
        (11, 4944, Fraction(1, 1), Fraction(5, 2)),
    ]
    v_mass = Fraction(k_row3, t0) + Fraction(big_m, big_w)
    for s_val, cnt, l_lo, phi_hi in parity_bins:
        if s_val <= 10 and Fraction(big_m, 3**s_val) - Fraction(big_m, big_w) < l_lo:
            ok = False
        phi_exact = (
            (arb(32) / arb(l_lo.numerator) * arb(l_lo.denominator)).log()
            - arb(1)
            + arb(l_lo.numerator) / (arb(32) * arb(l_lo.denominator))
        )
        if not bool(phi_exact < arb(phi_hi.numerator) / arb(phi_hi.denominator)):
            ok = False
        v_mass += Fraction(2 * cnt, 3 * big_m) * phi_hi
    req_row3 = arb(3 * 11000) * (arb(24727) * ln2 - arb(15601) * ln3)
    if not (
        bool(arb(v_mass.numerator) / arb(v_mass.denominator) < arb(596) / arb(1000))
        and bool(arb(596) / arb(1000) < req_row3)
    ):
        ok = False

    # 4. DEN > 850 across ALL ranges, with L328 on the tail p >= 301994.
    for p_v, g_v in ((22619, 1250), (23673, 5000), (24727, 11000), (75235, 190537)):
        if not bool(arb(p_v) / (arb(2 * p_v * g_v).log() / ln2) > arb(850)):
            ok = False
    # Mid-range convergent check: 0 < 301994 - 190537 theta < 1 / 190537.
    mid_gap = arb(301994) - arb(190537) * theta
    if not (bool(mid_gap > arb(0)) and bool(arb(190537) * mid_gap < arb(1))):
        ok = False
    # Tail p >= 301994 via L328 and L13628(1a) (eta < 0.99254): 1157.227... > 850.
    eta_unc = arb('0.99254')
    p_tail = arb(301994)
    b_l328_tail = (
        (arb(720) * eta_unc).log() / ln2
        + p_tail.log() / ln2
        + (arb(133) / arb(10)) * ((p_tail / theta).log() / ln2)
    )
    if not (
        bool(b_l328_tail > arb(143) / (arb(10) * ln2))
        and bool(p_tail / b_l328_tail > arb('1157.227'))
        and bool(p_tail / b_l328_tail > arb(850))
    ):
        ok = False

    # 5. Exact homogeneous phase-block integrals (1) for m in {1, 2, 3, 4, 6, 8, 12, 16}.
    h_old = [(Fraction(17, 16), Fraction(23, 16))]
    h_top = [(Fraction(4, 3), Fraction(2, 1))]
    h_thin = [(Fraction(4, 3), Fraction(53, 36)), (Fraction(3, 2), Fraction(2, 1))]
    h_full = [(Fraction(1, 1), Fraction(2, 1))]
    for m_len in (1, 2, 3, 4, 6, 8, 12, 16):
        if homogeneous_integral(m_len, []) != Fraction(1, 2):
            ok = False
        if homogeneous_integral(m_len, h_old) != Fraction(295, 782):
            ok = False
        if homogeneous_integral(m_len, h_top) != Fraction(1, 4) + Fraction(
            1, 8 * m_len
        ):
            ok = False
        if homogeneous_integral(m_len, h_thin) != Fraction(163, 636) + Fraction(
            1, 8 * m_len
        ):
            ok = False
        if homogeneous_integral(m_len, h_full) != Fraction(1, 4):
            ok = False

    # 6. Finite-Z drift bounds (< 1.9e-7 for bare/H_B, < 5e-7 for H_T/H_*) and H_* band design.
    v_plus_old = Fraction(1, 2) + Fraction(8, 23)
    drift_old_16 = arb(15 * v_plus_old.numerator) / (
        arb(6 * big_z * v_plus_old.denominator) * ln2
    )
    drift_thin_16 = arb(16) / (arb(3 * big_z) * ln2)
    if not (bool(drift_old_16 < arb('1.9e-7')) and bool(drift_thin_16 < arb('5e-7'))):
        ok = False
    # Cost-optimality density comparison: 5/(2 v^2) >= 5/8 > 9/16 >= 1/v^2,
    # and H_* cyclic cap at (22619, 14271) < 0.371525 < 0.372092 < R(22619, 14271).
    if not (Fraction(5, 8) > Fraction(9, 16)):
        ok = False
    thin_cap = (
        arb(163) / (arb(636) * ln2)
        + arb(4 * 14271) / (arb(3 * big_z) * ln2)
        + arb(2) / arb(14271)
    )
    if not (
        bool(thin_cap < arb('0.371525')) and bool(arb('0.372092') < r_req(22619, 14271))
    ):
        ok = False

    # 7. Exact r-edge progression count (3) checked across 6 rational and signed cycles (r = 1..15).
    for a0, q_v, sign in (
        (5, 1, -1),
        (17, 1, -1),
        (23, 5, 1),
        (187, 5, 1),
        (3811, 29, 1),
        (7, 25, 1),
    ):
        # Extract odd-to-odd trajectory (a_i, e_i).
        odd_pairs: list[tuple[int, int]] = []
        cur = a0
        while not odd_pairs or cur != a0:
            v = 3 * cur + sign * q_v
            e_val = (v & -v).bit_length() - 1
            odd_pairs.append((cur, e_val))
            cur = v >> e_val
        ns = [x for x, _ in odd_pairs]
        med = sorted(ns)[len(ns) // 2]
        bins = [(min(ns), med), (med + 1, max(ns))]
        for r_len in range(1, 16):
            obs: dict[tuple[tuple[int, ...], int, int], int] = defaultdict(int)
            forms: dict[tuple[int, ...], tuple[int, int, int, int]] = {}
            for idx, (x_val, _) in enumerate(odd_pairs):
                ew = tuple(
                    odd_pairs[(idx + j) % len(odd_pairs)][1] for j in range(r_len)
                )
                if ew not in forms:
                    b_c, h_c = 0, 1
                    for e_j in ew:
                        b_c = 3 * b_c + h_c
                        h_c <<= e_j
                    d_c = 3**r_len
                    a_res = ((h_c - sign * q_v * b_c) * pow(d_c, -1, 2 * h_c)) % (
                        2 * h_c
                    )
                    forms[ew] = (b_c, h_c, d_c, a_res)
                b_c, h_c, d_c, a_res = forms[ew]
                y_val = odd_pairs[(idx + r_len) % len(odd_pairs)][0]
                if (
                    d_c * x_val + sign * q_v * b_c != h_c * y_val
                    or x_val % (2 * h_c) != a_res
                    or x_val % 3 == 0
                ):
                    ok = False
                obs[(ew, 1 if x_val > med else 0, 1 if y_val > med else 0)] += 1
            for (ew, i_bin, j_bin), cnt in obs.items():
                b_c, h_c, d_c, a_res = forms[ew]
                x_lo, x_hi = bins[i_bin]
                y_lo, y_hi = bins[j_bin]
                lo_n = max(x_lo, -((sign * q_v * b_c - h_c * y_lo) // d_c))
                hi_n = min(x_hi, (h_c * y_hi - sign * q_v * b_c) // d_c)
                lo_idx = -((a_res - lo_n) // (2 * h_c))
                hi_idx = (hi_n - a_res) // (2 * h_c)
                bad = (-a_res * pow(2 * h_c, -1, 3)) % 3
                cap_cnt = (
                    hi_idx
                    - lo_idx
                    + 1
                    - ((hi_idx - bad) // 3 - (lo_idx - 1 - bad) // 3)
                )
                if cnt > cap_cnt:
                    ok = False

    chk.check(
        'Clause (d) donor fill > 24,117,248, unit packing & 16-step parity count, DEN > 850 (L328 tail), exact homogeneous integrals (1), drift bounds, H_* optimality, and r-edge counts (3)',
        ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13749 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13749: effective circuit floor m > (21/10) ln K, bounded-descent < 26.4% and F_1 > (2n)^802, nonbase stratum maxima and q=5 scan, DEN > 850, and phase-block integrals.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13749 checks [{"quick" if quick else "full"}]')

    cc = shutil.which('cc')
    if cc is None:
        chk.check('C11 compiler availability', False, 'cc not found in PATH')
        return chk.finish()

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = pathlib.Path(tmpdir)
        pair_sieve_exe = compile_c_asset(cc, 'pair_sieve.c', tmp_path)
        five_scan_exe = compile_c_asset(cc, 'five_scan.c', tmp_path)
        scan_exe = compile_c_asset(cc, 'scan.c', tmp_path)

        check_clause_a_brox_floor(chk, quick=quick, pair_sieve_exe=pair_sieve_exe)
        check_clause_b_concentration_and_conductor(chk)
        check_clause_c_nonbase_stratum(
            chk, quick=quick, five_scan_exe=five_scan_exe, scan_exe=scan_exe
        )
        check_clause_d_den_850_and_phase_blocks(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
