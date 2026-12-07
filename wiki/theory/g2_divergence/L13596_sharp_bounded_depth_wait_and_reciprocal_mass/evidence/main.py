"""Exact integer and rational checks for L13596 (sharp bounded-depth pd wait and mass)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def t_step(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) >> 1 if (x & 1) else (x >> 1)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise ValueError(f'v2 requires positive integer, got {n}')
    return (n & -n).bit_length() - 1


def complete_orbit(n: int) -> tuple[list[int], list[int]]:
    """Return (preperiod, cycle) for a positive start reaching the 1-2 cycle."""
    xs = [n]
    seen_one = n == 1
    x = n
    while True:
        x = t_step(x)
        xs.append(x)
        if x == 1:
            if seen_one:
                break
            seen_one = True
    k0 = xs.index(1)
    if xs[k0] != 1 or xs[k0 + 1] != 2 or xs[k0 + 2] != 1:
        raise RuntimeError(f'unexpected cycle structure for n={n}')
    return xs[:k0], [1, 2]


def compute_orbit_depths_and_pd(
    pre: list[int], cyc: list[int]
) -> tuple[list[int], list[bool]]:
    """Compute exact orbit depths and pd flags over preperiod plus three cycles."""
    k0 = len(pre)
    period = len(cyc)
    max_a = max(v2(x + 1) for x in pre + cyc)
    horizon = k0 + 6 * period + 3 * max_a + 10
    xs = [pre[k] if k < k0 else cyc[(k - k0) % period] for k in range(horizon)]
    depths = [v2(x + 1) for x in xs]
    scores = [3 * depths[k] - 2 * k for k in range(horizon)]
    suf_max = [0] * horizon
    cur = -(10**18)
    for k in range(horizon - 1, -1, -1):
        if scores[k] > cur:
            cur = scores[k]
        suf_max[k] = cur
    n_check = k0 + 3 * period
    for k in range(n_check):
        if 3 - 2 * horizon >= suf_max[k]:
            raise RuntimeError(f'horizon {horizon} too short at k={k}')
    pd = [scores[k] == suf_max[k] for k in range(n_check)]
    return depths[:n_check], pd


def check_sharp_wait(checker: Checker, n_max: int, b_max: int) -> None:
    """Verify clause (a) across complete orbits, orbit witnesses, and attainment words."""
    wait_ok = True
    for n in range(1, n_max + 1):
        pre, cyc = complete_orbit(n)
        depths, pd = compute_orbit_depths_and_pd(pre, cyc)
        n_len = len(depths)
        suf_a = [0] * n_len
        cur = 1
        for k in range(n_len - 1, -1, -1):
            if depths[k] > cur:
                cur = depths[k]
            suf_a[k] = cur
        for k in range(len(pre) + 2):
            bk = suf_a[k]
            u = k
            while not pd[u]:
                u += 1
            if u - k > (3 * bk - 1) // 2:
                wait_ok = False
    checker.check(f'pd wait u - k <= floor((3B - 1)/2) across n = 1..{n_max}', wait_ok)

    witness_ok = True
    for n_wit, b_wit, u_wit in ((2, 1, 1), (12, 2, 2)):
        pre, cyc = complete_orbit(n_wit)
        depths, pd = compute_orbit_depths_and_pd(pre, cyc)
        first_pd = next(i for i, flag in enumerate(pd) if flag)
        if max(depths) != b_wit or first_pd != u_wit or u_wit != (3 * b_wit - 1) // 2:
            witness_ok = False
    checker.check(
        'complete-orbit attainment witnesses n = 2 (B = 1) and n = 12 (B = 2)',
        witness_ok,
    )

    word_ok = True
    for b_val in range(1, b_max + 1):
        s_b = (3 * b_val - 1) // 2
        word = [0] * s_b + [1] * b_val + [0, 1] * (3 * b_val + 10)
        w_len = len(word)
        depths = [0] * (w_len - 2)
        for t in range(w_len - 2):
            run = 0
            while word[t + run] == 1:
                run += 1
            depths[t] = run
            if run > b_val:
                word_ok = False
        scores = [3 * depths[t] - 2 * t for t in range(w_len - 2)]
        if 3 - 2 * (w_len - 2) >= scores[s_b]:
            word_ok = False
        for t in range(s_b):
            if scores[t] >= scores[s_b]:
                word_ok = False
        for t in range(s_b + 1, w_len - 2):
            if scores[t] >= scores[s_b]:
                word_ok = False
        if b_val % 2 == 0 and s_b != (3 * b_val) // 2 - 1:
            word_ok = False
    checker.check(
        f'w^(B) exact attainment of floor((3B - 1)/2) for B = 1..{b_max}', word_ok
    )


def check_terras_and_mass(checker: Checker, j_inj_max: int, j_sb_max: int) -> None:
    """Verify clause (b): Terras shift/injectivity, generating functions, and S_B census."""
    shift_ok = True
    for r in range(1, 7):
        for m in range(1, 20):
            for c in (1, 3, 5):
                xm = m
                xmp = m + c * (1 << r)
                om = 0
                for t in range(r):
                    if xmp != xm + c * (3**om) * (1 << (r - t)) or (xmp & 1) != (
                        xm & 1
                    ):
                        shift_ok = False
                    if xm & 1:
                        om += 1
                    xm = t_step(xm)
                    xmp = t_step(xmp)
                if xmp != xm + c * (3**om) or (xmp & 1) == (xm & 1):
                    shift_ok = False
    checker.check('unconditional odd-c Terras shift identity (r = 1..6)', shift_ok)

    inj_ok = True
    for j in range(j_inj_max + 1):
        seen: set[tuple[int, ...]] = set()
        for m in range(1 << j, 1 << (j + 1)):
            x = m
            bits: list[int] = []
            for _ in range(j):
                bits.append(x & 1)
                x = t_step(x)
            seen.add(tuple(bits))
        if len(seen) != (1 << j):
            inj_ok = False
    checker.check(
        f'Terras parity-prefix injectivity on [2^j, 2^(j+1)) for j = 0..{j_inj_max}',
        inj_ok,
    )

    gf_ok = True
    for b_val in range(1, 11):
        j_max = 400 if b_val <= 4 else 120 + 4 * b_val
        counts = [0] * (j_max + 1)
        for j in range(b_val + 1):
            counts[j] = 1 << j
        for j in range(b_val + 1, j_max + 1):
            counts[j] = sum(counts[j - 1 - r] for r in range(b_val + 1))
        if b_val <= 4:
            forbid = '1' * (b_val + 1)
            for j in range(1, 11):
                cnt_all = sum(
                    1 for x in range(1 << j) if forbid not in format(x, f'0{j}b')
                )
                cnt_one = sum(
                    1
                    for x in range(1 << (j - 1), 1 << j)
                    if forbid not in format(x, f'0{j}b')
                )
                if cnt_all != counts[j] or cnt_one != counts[j] - counts[j - 1]:
                    gf_ok = False
        s_all = sum(Fraction(counts[j], 1 << j) for j in range(j_max + 1))
        s_one = sum(
            Fraction(counts[j] - counts[j - 1], 1 << j) for j in range(1, j_max + 1)
        )
        target_all = Fraction((1 << (b_val + 2)) - 2)
        target_one = Fraction((1 << (b_val + 1)) - 2)
        boundary_tail = sum(
            Fraction(counts[j], 1 << (j + r))
            for r in range(1, b_val + 2)
            for j in range(j_max + 1 - r, j_max + 1)
        )
        if s_all + (1 << (b_val + 1)) * boundary_tail != target_all:
            gf_ok = False
        if s_all >= target_all or s_one >= target_one:
            gf_ok = False
        if s_one != Fraction(1, 2) * s_all - 1 + Fraction(
            counts[j_max], 1 << (j_max + 1)
        ):
            gf_ok = False
        lhs = (1 - sum(Fraction(1, 1 << r) for r in range(1, b_val + 2))) * target_all
        rhs = sum(Fraction(1, 1 << s) for s in range(b_val + 1))
        if lhs != rhs or Fraction(1, 2) * target_all - 1 != target_one:
            gf_ok = False
    checker.check(
        'exact rational generating-function identities for 2^(B+1) - 1 and 2^(B+1) - 2',
        gf_ok,
    )

    max_depth_memo: dict[int, int] = {1: 1, 2: 1}

    def orbit_max_depth(m: int) -> int:
        """Return maximum depth along the forward shortcut orbit of m."""
        path: list[int] = []
        x = m
        while x not in max_depth_memo:
            path.append(x)
            x = t_step(x)
        cur = max_depth_memo[x]
        for val in reversed(path):
            d_val = v2(val + 1)
            if d_val > cur:
                cur = d_val
            max_depth_memo[val] = cur
        return cur

    sb_ok = True
    for b_val in range(1, 5):
        counts = [1 << j for j in range(b_val + 1)]
        for j in range(b_val + 1, j_sb_max + 2):
            counts.append(sum(counts[j - 1 - r] for r in range(b_val + 1)))
        recip_sum = Fraction(0)
        for j in range(1, j_sb_max + 1):
            cnt = 0
            for m in range((1 << j) + 1, 1 << (j + 1), 2):
                if orbit_max_depth(m) <= b_val:
                    cnt += 1
                    recip_sum += Fraction(1, m)
            if cnt > counts[j] - counts[j - 1]:
                sb_ok = False
        if recip_sum > Fraction((1 << (b_val + 1)) - 2):
            sb_ok = False
    checker.check(
        f'direct S_B dyadic counts and reciprocal sums below 2^{j_sb_max + 1}', sb_ok
    )


def main() -> int:
    """Run exact integer and rational verification for L13596."""
    parser = evidence_parser(
        'Exact checks for L13596 (sharp bounded-depth pd wait and mass)'
    )
    args = parser.parse_args()
    checker = Checker()

    if args.quick:
        check_sharp_wait(checker, n_max=200, b_max=12)
        check_terras_and_mass(checker, j_inj_max=8, j_sb_max=9)
    else:
        check_sharp_wait(checker, n_max=1000, b_max=25)
        check_terras_and_mass(checker, j_inj_max=10, j_sb_max=12)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
