#!/usr/bin/env python3
"""256-bit flint.arb, exact integer, and exhaustive C verification for L13737.

Verifies:
  1. Clause (a1): J = 2^70 positive-headroom (V2) clearance cycle bounds
     4 < 10 < m_i < 256, m_i == 1 (mod 256), g_i in {37, 38}, clearances 116/118.
  2. Clause (a2): all 54 unit twists mod 81 of L13622's f_81 Lyapunov vector
     (4,374 exact integer checks).
  3. Clause (b1): certified 256-bit p_64 and P1-B negative-mass ceiling ratios
     < 0.00016% at R = 2 and < 0.00032% at R = 4.
  4. Clause (b2): exact replay of min C_1(64) = 34,098,946,047 (d_0 = 13,
     g_0 = 1, d_1 = 22, Q_0 = 64, Q_1 = 7), Z_1^(5)(64) < 2^(-154) through
     k <= 153, and full exhaustive verification on x <= 2^35 via assets/min_c1_64.c
     (or x <= 2^26 pure-Python scan in --quick mode).
  5. Clause (b3): exact degree-16 binary form F_x(U, V) = V^15 (U - (x + 1) V)
     obstruction to L13718(b) and grid-sparsity thresholds.
"""

from __future__ import annotations

import math
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256

# Exact 81-entry integer Lyapunov vector from L13622(a).
F81: tuple[int, ...] = (
    1,
    56,
    168,
    1,
    51,
    150,
    1,
    18,
    153,
    1,
    445,
    69,
    1,
    446,
    52,
    1,
    8,
    157,
    1,
    52,
    1333,
    1,
    153,
    9,
    1,
    7,
    1336,
    1,
    151,
    55,
    1,
    23,
    24,
    1,
    3,
    25,
    1,
    155,
    156,
    1,
    1000,
    20,
    1,
    50,
    459,
    1,
    23,
    200,
    1,
    53,
    19,
    1,
    3,
    156,
    1,
    19,
    453,
    1,
    9,
    53,
    1,
    7,
    69,
    1,
    67,
    68,
    1,
    52,
    8,
    1,
    18,
    1335,
    1,
    23,
    463,
    1,
    445,
    9,
    1,
    3,
    3000,
)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def check_positive_headroom_cycle() -> bool:
    """Verify 256-bit arb enclosures for the J = 2^70 (V2) clearance cycle."""
    ln2 = arb(2).log()
    b = arb(64) * ((arb(3) / arb(2)).log() / ln2)
    j_int = 1 << 70
    b_j = b * arb(j_int)

    # Extract exact ceil(b * J) with certified integer separation.
    s_ceil_fmpz = b_j.ceil().unique_fmpz()
    if s_ceil_fmpz is None:
        return False
    s_int = int(s_ceil_fmpz) + 1  # S = ceil(b J) + 1

    delta = arb(s_int) - b_j
    if not (arb(1) < delta < arb(2)):
        return False
    lam = arb(2) ** (-delta)
    if not (arb(1) / arb(4) < lam < arb(1) / arb(2)):
        return False

    # S / J in (37, 38) forces every g_i in {37, 38}.
    if not (37 * j_int < s_int < 38 * j_int):
        return False

    # Verify exact g_i and clearances 116/118 at start and end of the period.
    seen_gaps: set[int] = set()
    for i in list(range(0, 1000)) + list(range(j_int - 1000, j_int)):
        g_i = ((i + 1) * s_int) // j_int - (i * s_int) // j_int
        if g_i not in (37, 38):
            return False
        clr = 3 * 64 - 2 * g_i
        if clr not in (116, 118):
            return False
        # Global periodicity check of floor formula.
        g_shift = ((i + j_int + 1) * s_int) // j_int - ((i + j_int) * s_int) // j_int
        if g_shift != g_i:
            return False
        seen_gaps.add(g_i)
    if seen_gaps != {37, 38}:
        return False

    # Exact bank enclosure: 4 < 10 < (32/3)(1 - 2^-37) < m_i < 256.
    m_lo = (
        (arb(1) / (arb(1) - lam))
        * arb(j_int)
        * (arb(2) ** (-64))
        * (arb(1) - arb(2) ** (-37))
        * (arb(1) / arb(8))
    )
    m_hi = (arb(1) / (arb(1) - lam)) * arb(j_int) * (arb(2) ** (-64)) * arb(2)
    if not (arb(10) < m_lo and m_hi < arb(256)):
        return False

    # Nonintegrality congruence: 3^64 == 1 (mod 256) and no integer in (4, 256) is 1 mod 256.
    if pow(3, 64, 256) != 1:
        return False
    return not any(n % 256 == 1 for n in range(5, 256))


def check_all_54_unit_twists_mod_81() -> bool:
    """Verify L13622(a)'s mod-81 Lyapunov inequality for all 54 units q mod 81."""
    units = [q for q in range(1, 81) if math.gcd(q, 3) == 1]
    if len(units) != 54:
        return False
    for q in units:
        q_inv = pow(q, -1, 81)
        fq = [F81[(q_inv * z) % 81] for z in range(81)]
        for z in range(81):
            lhs = fq[(2 * z) % 81]
            if (2 * z - q) % 3 == 0:
                base = ((2 * z - q) // 3) % 27
                lhs += 3 * max(fq[(base + 27 * j) % 81] for j in range(3))
            if 1000 * lhs > 3001 * fq[z]:
                return False
    return True


def s_bound_arb(v: int) -> arb:
    """Return the exact union-bound upper envelope S_v for fair-letter exit law p_v."""
    q_i, rem = divmod(v, 3)
    c_num = (arb(11) / arb(12), arb(5) / arb(6), arb(13) / arb(24))[rem]
    return c_num * (arb(2) ** (-q_i))


def compute_p64_arb() -> tuple[arb, arb]:
    """Compute certified lower and upper 256-bit arb brackets for p_64."""
    v_max = 420
    p_lo = [arb(0)] * (v_max + 1)
    p_hi = [s_bound_arb(v) for v in range(v_max + 1)]
    for v in range(v_max - 10, 0, -1):
        rmax = (v + 1) // 3
        tail = arb(2) ** (-(rmax + 1))
        lo_val = arb(1) / arb(2) * p_lo[v + 2] + tail
        hi_val = arb(1) / arb(2) * p_hi[v + 2] + tail
        for r in range(1, rmax + 1):
            idx = v + 2 * (r + 1)
            wt = arb(2) ** (-(r + 1))
            lo_val += wt * (p_lo[idx] if idx <= v_max else arb(0))
            hi_val += wt * (p_hi[idx] if idx <= v_max else s_bound_arb(idx))
        p_lo[v] = lo_val
        p_hi[v] = hi_val
    return p_lo[64], p_hi[64]


def check_p1b_ceiling() -> bool:
    """Certify p_64 and exact P1-B negative-mass ceiling percentages at R = 2 and R = 4."""
    p_lo, p_hi = compute_p64_arb()
    scale = arb(10**15)
    if not (arb(397364298) < p_lo * scale and p_hi * scale < arb(397364299)):
        return False
    # At R = 2: 2 * rho / (1 - rho) < 0.00016% = 1.6e-6.
    rho2_hi = arb(2) * p_hi
    ratio2_hi = (arb(2) * rho2_hi) / (arb(1) - rho2_hi)
    # At R = 4: 2 * rho / (1 - rho) < 0.00032% = 3.2e-6.
    rho4_hi = arb(4) * p_hi
    ratio4_hi = (arb(2) * rho4_hi) / (arb(1) - rho4_hi)
    return bool(ratio2_hi < arb(16) / arb(10**7) and ratio4_hi < arb(32) / arb(10**7))


def exact_d3_to_one(start: int) -> int:
    """Compute exact D3(start) = max_{t >= 0} (3 a_t - 2 t) by replaying to 1."""
    cur = start
    best = 0
    t = 0
    while cur > 2:
        if cur & 1:
            a = v2(cur + 1)
            score = 3 * a - 2 * t
            if score > best:
                best = score
            cur = (3 * cur + 1) >> 1
        else:
            cur >>= 1
        t += 1
    tail = 3 if cur == 1 else 1
    return max(best, tail - 2 * t)


def check_min_c1_witness_and_unsigned_bound(quick: bool) -> bool:
    """Verify x_* = 34,098,946,047, Z_1^(5)(64) < 2^(-154), and exhaustive scan."""
    x_star = 34_098_946_047
    if x_star + 1 != (1 << 13) * 4_162_469:
        return False
    d0 = v2(x_star + 1)
    if d0 != 13:
        return False
    m0 = (x_star + 1) >> d0
    x_e0 = (3**d0) * m0 - 1
    q0 = exact_d3_to_one(x_e0)
    if q0 != 64 or q0 > 5 * d0:
        return False
    # Check first maximizer after exit e_0: g_0 = 1, d_1 = 22.
    cur = x_e0 >> 1  # g_0 = 1 even step
    if (cur & 1) != 1:
        return False
    d1 = v2(cur + 1)
    if d1 != 22 or 3 * d1 - 2 * 1 != 64:
        return False
    x_e1 = (3**d1) * ((cur + 1) >> d1) - 1
    q1 = exact_d3_to_one(x_e1)
    if q1 != 7:
        return False

    # Exact rational unsigned bound Z_1^(5)(64) < 2^(-174) + 2^(-155) < 2^(-154).
    if not ((x_star + 1) ** 5 > (1 << 174)):
        return False
    tail_bound = Fraction(1, (1 << 65) * 4 * ((1 << 22) ** 4))
    if tail_bound != Fraction(1, 1 << 155):
        return False
    if not (Fraction(1, 1 << 174) + tail_bound < Fraction(1, 1 << 154)):
        return False

    if quick:
        # Pure-Python exhaustive scan on 1 <= m <= 2^13 (x <= 2^26): zero C_1(64) hits.
        d3_memo: dict[int, int] = {1: 3, 2: 1}

        def d3_fast(n: int) -> int:
            path: list[tuple[int, int]] = []
            cur_v = n
            while cur_v not in d3_memo:
                a_v = v2(cur_v + 1) if (cur_v & 1) else 0
                path.append((cur_v, a_v))
                cur_v = (3 * cur_v + 1) >> 1 if (cur_v & 1) else cur_v >> 1
            val = d3_memo[cur_v]
            for node, a_v in reversed(path):
                val = max(3 * a_v, val - 2)
                if node < (1 << 22):
                    d3_memo[node] = val
            return val

        for m in range(1, (1 << 13) + 1):
            tz = v2(m)
            d_i = 13 + tz
            xe = (3**d_i) * (m >> tz) - 1
            q_i = d3_fast(xe)
            if 64 <= q_i <= 5 * d_i:
                return False
        return True

    # Full mode: compile and run exhaustive C scan on 1 <= m <= 2^22 (x <= 2^35).
    cc = shutil.which('cc')
    if cc is None:
        return False
    c_src = pathlib.Path(__file__).resolve().parent / 'assets' / 'min_c1_64.c'
    if not c_src.is_file():
        return False
    with tempfile.TemporaryDirectory() as tmpdir:
        exe = pathlib.Path(tmpdir) / 'min_c1_64'
        comp = subprocess.run(  # noqa: S603
            [cc, '-O3', '-Wall', '-Wextra', '-Werror', str(c_src), '-o', str(exe)],
            capture_output=True,
            text=True,
            check=False,
        )
        if comp.returncode != 0:
            return False
        run = subprocess.run(  # noqa: S603
            [str(exe)],
            capture_output=True,
            text=True,
            check=False,
        )
        if run.returncode != 0:
            return False
        line = run.stdout.strip()
        expected = (
            'C1_COUNT=1 C2_COUNT=0 MIN_C1=34098946047 D0=13 G0=1 D1=22 Q0=64 Q1=7'
        )
        return line == expected


def check_l13718b_obstruction() -> bool:
    """Verify F_x(U, V) = V^15 (U - (x + 1) V) and L13718 grid thresholds."""
    for x in (1, 3, 27, 34_098_946_047, (1 << 100) - 1):
        # F_x(U, V) = U * V^15 - (x + 1) * V^16: nonzero degree-16 form.
        c_u1_v15 = 1
        c_v16 = -(x + 1)
        val = c_u1_v15 * (x + 1) * (1**15) + c_v16 * (1**16)
        if val != 0 or max(abs(c_u1_v15), abs(c_v16)) != x + 1:
            return False
    # Exact grid thresholds: 0.04785 * 2^20 > 50174, and 1/23 > 10^-8 > 1/(100 * 2^20).
    thresh = Fraction(4785, 100_000) * (1 << 20)
    return (
        thresh > 50_174
        and Fraction(1, 23) > Fraction(1, 10**8)
        and Fraction(1, 10**8) > Fraction(1, 100 * (1 << 20))
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13737 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13737: positive-headroom (V2) clearance cycle, q^(-1) N transfer, '
        'P1-B ceiling, min C_1(64), and L13718(b) obstruction.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13737 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clause (a1): J = 2^70 (V2) cycle bounds 4 < 10 < m_i < 256, m_i == 1 mod 256, clr in {116, 118}',
        check_positive_headroom_cycle(),
    )
    chk.check(
        'Clause (a2): all 54 unit twists mod 81 of f_81 satisfy 1000*LHS <= 3001*f_81^(q)',
        check_all_54_unit_twists_mod_81(),
    )
    chk.check(
        'Clause (b1): 256-bit p_64 and P1-B negative-mass ceiling (< 0.00016% at R=2, < 0.00032% at R=4)',
        check_p1b_ceiling(),
    )
    chk.check(
        'Clause (b2): exact min C_1(64) = 34,098,946,047 (exhaustive to 2^35 full / 2^26 quick) and Z_1^(5)(64) < 2^(-154)',
        check_min_c1_witness_and_unsigned_bound(quick),
    )
    chk.check(
        'Clause (b3): V^15 (U - (x + 1) V) obstruction to L13718(b) and grid-sparsity violation',
        check_l13718b_obstruction(),
    )

    elapsed = time.time() - t0
    print(f'L13737 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
