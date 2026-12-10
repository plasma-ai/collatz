#!/usr/bin/env python3
"""Zero-assert exact-integer and flint.arb verification suite for L13757.

Verifies:
  1. Certified flint.arb analytic constants: kappa = (2 - log_2(3))^(-1),
     exact level-2 roots alpha_3(2,1) = 0.436588393391... and
     alpha_5(2,1) = 0.257795312401..., quinary Haar ceiling
     beta = 0.650918639897975... in (6509/10000, 651/1000), and retarded
     backward-tree sums (< 3 at p=3, theta=3/4; < 5 at p=5, theta=1/2).
  2. Live construction and independent unrounded exact-integer verification
     across all physical carries (d in {1, -1, 5} for p=3; d=1 for p=5):
     - Full mode: all 28 one-step LP certificates (p=3 levels 2,4,8,11,12,13
       reaching (863/1000, 864/1000); p=5 levels 2..9 reaching
       (464/1000, 465/1000)) AND all 18 coherent multi-step block certificates
       ((3,8,b=2..4), (3,10,b=3), (3,11,b=2) -> (845/1000, 846/1000) > alpha_3(11,1),
       (5,5,b=2..4) -> (411/1000, 412/1000) > alpha_5(6,1), and (5,7,b=2)).
     - Quick mode (--quick): exact-integer verification of the frontier
       brackets (3,13,b=1), (3,11,b=1), (3,11,b=2), (5,9,b=1), (5,5,b=4),
       and (3,2,b=1), (5,2,b=1).
  3. Exact arithmetic verification of sterile replacement 3(4u+d)+d = 4(3u+d),
     odd-class transport into 21 mod 864 and 1 mod 162, quinary transitivity
     of <F_1, F_2> on Z/3^b Z (b=1..4), and 2^24 witness replays (the 5 late
     3x+1 hits in 21 mod 864 taking 150, 164, 164, 150, 150 odd steps, and
     the 3-step 3x-1 witnesses 163->17, 811->5, 21->17).
"""

from __future__ import annotations

import sys
from fractions import Fraction

import flint
import numpy as np

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 60

D = 1 << 24
V = 1 << 30

ONE_STEP_SPECS: tuple[tuple[int, int, int, int], ...] = (
    (3, 2, 436, 437),
    (3, 4, 689, 690),
    (3, 8, 803, 804),
    (3, 11, 841, 842),
    (3, 12, 853, 854),
    (3, 13, 863, 864),
    (5, 2, 257, 258),
    (5, 3, 297, 298),
    (5, 4, 333, 334),
    (5, 5, 380, 381),
    (5, 6, 410, 411),
    (5, 7, 432, 433),
    (5, 8, 449, 450),
    (5, 9, 464, 465),
)

BLOCK_SPECS: tuple[tuple[int, int, int, int, int], ...] = (
    (3, 8, 2, 807, 808),
    (3, 8, 3, 811, 812),
    (3, 8, 4, 816, 817),
    (3, 10, 3, 837, 838),
    (3, 11, 2, 845, 846),
    (5, 5, 2, 391, 392),
    (5, 5, 3, 403, 404),
    (5, 5, 4, 411, 412),
    (5, 7, 2, 438, 439),
)

QUICK_ONE_STEP: set[tuple[int, int]] = {(3, 2), (3, 11), (3, 13), (5, 2), (5, 9)}
QUICK_BLOCKS: set[tuple[int, int, int]] = {(3, 11, 2), (5, 5, 4)}


def exact_coeff(num: int, den: int, theta: Fraction, upper: bool) -> tuple[int, bool]:
    """Compute exact integer bracket of D * (num/den)^theta via integer binary search."""
    a, b = theta.numerator, theta.denominator
    lo, hi = 0, 4 * D
    target = (D**b) * (num**a)
    denom = den**a
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if (mid**b) * denom <= target:
            lo = mid
        else:
            hi = mid
    bracket_ok = (lo**b) * denom <= target < (hi**b) * denom
    val = lo + (1 if (upper and (lo**b) * denom != target) else 0)
    return val, bracket_ok


def exact_weights(p: int, theta: Fraction, upper: bool) -> tuple[int, list[int], bool]:
    """Return exact integer weights (a, b_list) for operator F_{k, theta}."""
    a_val, ok = exact_coeff(1, 1 << (p - 1), theta, upper)
    b_list: list[int] = []
    for t in range(p - 1):
        bt, ok_t = exact_coeff(p, 1 << (1 + t), theta, upper)
        ok = ok and ok_t
        b_list.append(bt)
    return a_val, b_list, ok


def build_one_step_geometry(
    p: int, k: int
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Build index tables for 1-step phase operator on D_{p, k, 1}."""
    q = p**k
    n = p ** (k - 1)
    phase = (p + 1) // 2
    a_vals = phase + p * np.arange(n, dtype=np.int64)
    follow = ((1 << (p - 1)) * a_vals % q) // p
    child = (2 * a_vals - 1) // p
    wait = np.full(n, p - 1, dtype=np.int64)
    for t in range(p - 1):
        wait[((1 << t) * child) % p == phase] = t
    coarse = (((1 << wait) * child) % (q // p)) // p
    return follow, coarse, wait


def solve_one_step(
    p: int,
    k: int,
    theta: Fraction,
    upper: bool,
    geom: tuple[np.ndarray, np.ndarray, np.ndarray],
    limit: int = 420,
) -> tuple[list[int] | None, bool]:
    """Find positive integer witness v for 1-step operator via lazy integer iteration."""
    follow, group, wait = geom
    a_w, b_w, ok_w = exact_weights(p, theta, upper)
    if not ok_w:
        return None, False
    bg = np.array([*b_w, 0], dtype=np.int64)[wait]
    v = np.full(len(follow), V, dtype=np.int64)
    for _ in range(limit):
        mins = v.reshape(p, -1).min(axis=0)
        rhs = a_w * v[follow] + bg * mins[group]
        slack = D * v - rhs if upper else rhs - D * v
        if int(slack.min()) > 0:
            return v.tolist(), True
        z = (rhs // D + v) // 2
        v = (z * V) // int(z.max())
        if int(v.min()) <= 0:
            return None, False
    return None, False


def verify_one_step_exact(
    p: int, k: int, theta: Fraction, upper: bool, v: list[int], carry: int
) -> tuple[bool, int]:
    """Independent pure-Python arbitrary-precision exact row check for carry d."""
    q = p**k
    n = p ** (k - 1)
    if len(v) != n or min(v) <= 0:
        return False, -1
    phase = (p + 1) // 2
    inv = pow(carry, -1, q)
    a_w, b_w, ok_w = exact_weights(p, theta, upper)
    if not ok_w:
        return False, -1
    q_prev = q // p
    h_shift = 1 << (p - 1)
    min_gap: int | None = None
    for i, vi in enumerate(v):
        root = (carry * (phase + p * i)) % q
        first = ((h_shift * root) * inv % q) // p
        rhs = a_w * v[first]
        child, rem = divmod(2 * root - carry, p)
        if rem != 0:
            return False, -1
        if child % p != 0:
            delay = -1
            for t in range(p - 1):
                if ((child << t) - carry * phase) % p == 0:
                    delay = t
                    break
            if delay < 0:
                return False, -1
            s_res = (child << delay) % q_prev
            min_lift = min(
                v[((s_res + l_idx * q_prev) * inv % q) // p] for l_idx in range(p)
            )
            rhs += b_w[delay] * min_lift
        gap = D * vi - rhs if upper else rhs - D * vi
        if min_gap is None or gap < min_gap:
            min_gap = gap
    return (min_gap is not None and min_gap > 0), (
        min_gap if min_gap is not None else -1
    )


def build_block_tables(
    p: int, k: int, depth: int
) -> list[tuple[np.ndarray, np.ndarray, np.ndarray]]:
    """Build level transition tables for coherent b-step block operator."""
    phase = (p + 1) // 2
    h_shift = 1 << (p - 1)
    tables: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    for lv in range(k, k + depth):
        modulus = p**lv
        a_vals = phase + p * np.arange(modulus, dtype=np.int64)
        first = (h_shift * a_vals % modulus) // p
        child = (2 * a_vals - 1) // p
        delay = np.full(len(a_vals), p - 1, dtype=np.int64)
        for t in range(p - 1):
            delay[((1 << t) * child) % p == phase] = t
        idx = (((1 << delay) * child) % modulus) // p
        tables.append((first, idx, delay))
    return tables


def solve_block(
    p: int,
    k: int,
    depth: int,
    theta: Fraction,
    upper: bool,
    tables: list[tuple[np.ndarray, np.ndarray, np.ndarray]],
    limit: int = 240,
) -> tuple[list[int] | None, bool]:
    """Find positive integer witness v for coherent depth-b block operator."""
    a_w, b_w, ok_w = exact_weights(p, theta, upper)
    if not ok_w or (4**depth) * D * V >= (1 << 63):
        return None, False
    terms = [
        (a_w, np.array([*b_w, 0], dtype=np.int64)[delay], first, idx)
        for first, idx, delay in tables
    ]
    n = p ** (k - 1)
    v = np.full(n, V, dtype=np.int64)
    bias = D - 1 if upper else 0
    for _ in range(limit):
        cur = v
        for aw, bw, first, idx in terms:
            rhs = aw * cur[first] + bw * cur[idx]
            cur = (rhs + bias) // D
        out = cur.reshape(p**depth, n).min(axis=0)
        gap = v - out if upper else out - v
        if int(gap.min()) > 0:
            return v.tolist(), True
        z = (out + v) // 2
        while int(z.max()) > 4 * V:
            z = (z + 1) // 2
        v = (z * V) // int(z.max())
        if int(v.min()) <= 0:
            return None, False
    return None, False


def verify_block_exact(
    p: int,
    k: int,
    depth: int,
    theta: Fraction,
    upper: bool,
    start: list[int],
    carry: int,
) -> tuple[bool, int]:
    """Independent pure-Python unrounded exact-integer check with denominator D^depth."""
    n = p ** (k - 1)
    if len(start) != n or min(start) <= 0:
        return False, -1
    a_w, b_w, ok_w = exact_weights(p, theta, upper)
    if not ok_w:
        return False, -1
    phase = (p + 1) // 2
    h_shift = 1 << (p - 1)
    cur = list(start)
    for lv in range(k, k + depth):
        q = p**lv
        pq = p * q
        inv = pow(carry, -1, q)
        nxt: list[int] = []
        for i in range(q):
            root = (carry * (phase + p * i)) % pq
            first = ((h_shift * root) * inv % q) // p
            raw, rem = divmod(2 * root - carry, p)
            if rem != 0:
                return False, -1
            tot = a_w * cur[first]
            if raw % p != 0:
                delay = -1
                for j in range(p - 1):
                    if ((raw << (j + 1)) - carry) % p == 0:
                        delay = j
                        break
                if delay < 0:
                    return False, -1
                tot += b_w[delay] * cur[((raw << delay) * inv % q) // p]
            nxt.append(tot)
        cur = nxt
    scale = D**depth
    orient = -1 if upper else 1
    min_gap: int | None = None
    for i in range(n):
        best_i = min(cur[i::n])
        g_val = orient * (best_i - start[i] * scale)
        if min_gap is None or g_val < min_gap:
            min_gap = g_val
    return (min_gap is not None and min_gap > 0), (
        min_gap if min_gap is not None else -1
    )


def check_analytic_constants(chk: Checker) -> None:
    """Certify kappa, level-2 exact roots, quinary Haar ceiling beta, and retarded sums."""
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    kappa = flint.arb(1) / (flint.arb(2) - ln3 / ln2)
    chk.check(
        'kappa = (2 - log_2(3))^(-1) in (2.40942083, 2.40942084)',
        bool(flint.arb('2.40942083') < kappa) and bool(kappa < flint.arb('2.40942084')),
        f'kappa={kappa}',
    )

    # Exact level-2 ternary equation: (1/64)^s + (3/16)^s + (3/32)^s = 1
    def f3_lvl2(s: flint.arb) -> flint.arb:
        return (
            flint.arb(64) ** (-s)
            + (flint.arb(3) / flint.arb(16)) ** s
            + (flint.arb(3) / flint.arb(32)) ** s
            - flint.arb(1)
        )

    chk.check(
        'level-2 ternary root alpha_3(2,1) in (0.436588393391, 0.436588393392)',
        bool(f3_lvl2(flint.arb('0.436588393391')) > flint.arb(0))
        and bool(f3_lvl2(flint.arb('0.436588393392')) < flint.arb(0)),
    )

    # Exact level-2 quinary equation:
    # (1/16^5)^s + (5/32)^s + (5/4096)^s + (5/16384)^s + (5/524288)^s = 1
    def f5_lvl2(s: flint.arb) -> flint.arb:
        return (
            flint.arb(16**5) ** (-s)
            + (flint.arb(5) / flint.arb(32)) ** s
            + (flint.arb(5) / flint.arb(4096)) ** s
            + (flint.arb(5) / flint.arb(16384)) ** s
            + (flint.arb(5) / flint.arb(524288)) ** s
            - flint.arb(1)
        )

    chk.check(
        'level-2 quinary root alpha_5(2,1) in (0.257795312401, 0.257795312402)',
        bool(f5_lvl2(flint.arb('0.257795312401')) > flint.arb(0))
        and bool(f5_lvl2(flint.arb('0.257795312402')) < flint.arb(0)),
    )

    # Quinary Haar ceiling beta: 5^(s - 1) = 2^s - 1
    def g5(s: flint.arb) -> flint.arb:
        return flint.arb(5) ** (s - flint.arb(1)) - (flint.arb(2) ** s - flint.arb(1))

    chk.check(
        'quinary Haar ceiling beta in (0.650918639897975, 0.650918639897976) subset (6509/10000, 651/1000)',
        bool(g5(flint.arb('0.650918639897975')) > flint.arb(0))
        and bool(g5(flint.arb('0.650918639897976')) < flint.arb(0))
        and bool(g5(flint.arb(6509) / flint.arb(10000)) > flint.arb(0))
        and bool(g5(flint.arb(651) / flint.arb(1000)) < flint.arb(0)),
    )

    # Retarded backward-tree sums: < 3 for p=3, theta=3/4; < 5 for p=5, theta=1/2
    r3 = flint.arb(1) + (flint.arb(3) ** (flint.arb(3) / flint.arb(4))) / (
        (flint.arb(2) ** (flint.arb(3) / flint.arb(4)))
        * (flint.arb(2) ** (flint.arb(3) / flint.arb(4)) - flint.arb(1))
    )
    r5 = flint.arb(2) + flint.arb(5).sqrt() / (
        flint.arb(2) * (flint.arb(2).sqrt() - flint.arb(1))
    )
    chk.check(
        'retarded ternary ceiling sum(w_e) at theta=3/4 in (2.987998, 2.987999) < 3',
        bool(flint.arb('2.987998') < r3) and bool(r3 < flint.arb('2.987999')),
        f'r3={r3}',
    )
    chk.check(
        'retarded quinary ceiling sum(w_e) at theta=1/2 in (4.699172, 4.699173) < 5',
        bool(flint.arb('4.699172') < r5) and bool(r5 < flint.arb('4.699173')),
        f'r5={r5}',
    )


def accel_step(x: int, p: int, d: int) -> int:
    """Apply accelerated odd map S(x) = (p*x + d) / 2^(v_2(p*x + d))."""
    y = p * x + d
    return y >> ((y & -y).bit_length() - 1)


def check_algebra_and_witnesses(chk: Checker) -> None:
    """Check sterile replacement, class transport, quinary transitivity, and 2^24 witnesses."""
    # Sterile replacement 3(4u + d) + d == 4(3u + d)
    sterile_ok = True
    for d in (1, -1, 5):
        for u in range(3, 100, 6):
            if (
                accel_step(4 * u + d, 3, d) != accel_step(u, 3, d)
                or (4 * u + d) % 3 == 0
            ):
                sterile_ok = False
    chk.check(
        'sterile replacement u -> 4u + d preserves S(u) for all d in {1, -1, 5}',
        sterile_ok,
    )

    # Quinary transitivity of <F_1, F_2> on Z/3^b Z for b = 1..4
    trans_ok = True
    for b in range(1, 5):
        mod = 3**b
        inv2 = pow(2, -1, mod)
        inv4 = pow(4, -1, mod)
        seen = {0}
        queue = [0]
        while queue:
            v = queue.pop()
            for nxt in (((5 * v + 1) * inv2) % mod, ((5 * v + 1) * inv4) % mod):
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        if len(seen) != mod:
            trans_ok = False
    chk.check('quinary <F_1, F_2> transitive on Z/3^b Z for b = 1..4', trans_ok)

    # 2^24 witness replays: 5 late 3x+1 hits in 21 mod 864
    late_expected = (
        (4324341, 150),
        (14498805, 164),
        (15010293, 164),
        (16638069, 150),
        (16762485, 150),
    )
    late_ok = True
    for x0, exp_steps in late_expected:
        if x0 % 864 != 21 or x0 >= (1 << 24):
            late_ok = False
            continue
        x = x0
        steps = 0
        while x != 1 and steps <= 300:
            x = accel_step(x, 3, 1)
            steps += 1
        if x != 1 or steps != exp_steps:
            late_ok = False
    chk.check(
        '3x+1 h=24 late hits in 21 mod 864 match exact odd-step counts (150,164,164,150,150)',
        late_ok,
    )

    # 3x-1 3-step witnesses: 163 -> 17, 811 -> 5, 21 -> 17
    minus_w = ((163, 17, 162, 1), (811, 5, 162, 1), (21, 17, 864, 21))
    minus_ok = True
    for x0, target, mod, res in minus_w:
        if x0 % mod != res:
            minus_ok = False
        x = x0
        for _ in range(3):
            x = accel_step(x, 3, -1)
        if x != target:
            minus_ok = False
    chk.check(
        '3x-1 3-step witnesses 163->17, 811->5 (in 1 mod 162) and 21->17 (in 21 mod 864)',
        minus_ok,
    )

    # Exact rational fixed-target margin check: (1.96 + 0.26)/1.26 = 37/21 > 7/4
    chk.check(
        's14.3 checkpoint slope (1.96 + 0.26)/1.26 = 37/21 > 7/4 and 2^22 > 1440000',
        Fraction(196 + 26, 126) == Fraction(37, 21)
        and Fraction(37, 21) > Fraction(7, 4)
        and (1 << 22) > 1440000,
    )


def check_lp_certificates(chk: Checker, quick: bool) -> None:
    """Live-construct and exact-integer verify 1-step and coherent multi-step LP brackets."""
    n_one = 0
    for p, k, lo, hi in ONE_STEP_SPECS:
        if quick and (p, k) not in QUICK_ONE_STEP:
            continue
        geom = build_one_step_geometry(p, k)
        carries = (1, -1, 5) if p == 3 else (1,)
        all_ok = True
        for num, upper in ((lo, False), (hi, True)):
            theta = Fraction(num, 1000)
            v, solved = solve_one_step(p, k, theta, upper, geom)
            if not solved or v is None:
                all_ok = False
                continue
            for carry in carries:
                ok_c, _gap = verify_one_step_exact(p, k, theta, upper, v, carry)
                if not ok_c:
                    all_ok = False
        n_one += 2
        chk.check(
            f'1-step exact-int LP bracket p={p}, k={k}: {lo}/1000 < alpha_{p}({k},1) < {hi}/1000 (carries={carries})',
            all_ok,
        )

    n_blk = 0
    for p, k, depth, lo, hi in BLOCK_SPECS:
        if quick and (p, k, depth) not in QUICK_BLOCKS:
            continue
        tables = build_block_tables(p, k, depth)
        carries = (1, -1, 5) if p == 3 else (1,)
        all_ok = True
        for num, upper in ((lo, False), (hi, True)):
            theta = Fraction(num, 1000)
            v, solved = solve_block(p, k, depth, theta, upper, tables)
            if not solved or v is None:
                all_ok = False
                continue
            for carry in carries:
                ok_c, _gap = verify_block_exact(p, k, depth, theta, upper, v, carry)
                if not ok_c:
                    all_ok = False
        n_blk += 2
        chk.check(
            f'coherent block exact-int LP bracket p={p}, k={k}, b={depth}: {lo}/1000 < alpha_{p}({k},{depth}) < {hi}/1000',
            all_ok,
        )

    exp_one = 2 * len(QUICK_ONE_STEP) if quick else 2 * len(ONE_STEP_SPECS)
    exp_blk = 2 * len(QUICK_BLOCKS) if quick else 2 * len(BLOCK_SPECS)
    chk.check(
        f'certificate counts verified ({n_one} one-step, {n_blk} coherent blocks)',
        n_one == exp_one and n_blk == exp_blk,
    )


def main() -> int:
    """Run all L13757 evidence checks."""
    parser = evidence_parser(
        'Verify L13757 odd-class reduction and exact rational KL LP frontier.'
    )
    args = parser.parse_args()

    chk = Checker()
    check_analytic_constants(chk)
    check_algebra_and_witnesses(chk)
    check_lp_certificates(chk, quick=args.quick)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
