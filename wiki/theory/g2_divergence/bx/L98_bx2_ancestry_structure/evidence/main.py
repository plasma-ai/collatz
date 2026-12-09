#!/usr/bin/env python3
"""Evidence for L98 (BX2 ancestry structure).

What this checks
----------------
1. The dichotomy's preimage laws, exhaustive on genuine T
   (eps = +1) and T_minus (eps = -1) for every u <= N: preimages
   computed by brute force; zero-label u has exactly the even
   preimage 2u, unit-label u has 1 + [u = 2 eps mod 3] preimages,
   and the odd preimage, when present, is (2u - eps)/3.
2. Ray exactness by forward iteration: for zero-label roots of
   genuine T, every z <= M is classified (ancestor of u iff its
   orbit hits u before the attractor {1, 2}), and the ancestor set
   equals the even ray {2^j u} exactly.
3. The repaired zero-branch count bound on a sweep of zero-label
   roots u < 900, both signs: at sampled x >= s(u) = u the exact
   ray count c satisfies 2^(c-1) (u - 2) <= x (the integer form of
   c <= log2(x/(u - 2)) + 1, C1 = 1).
4. The range hypothesis is load-bearing: at u = 6, x = 1 (genuine
   T) the ancestor count of size <= 1 is 0 while the bound is -1;
   the unrestricted inequality fails (integer form: 2x >= u - 2
   fails).
5. The Ax2 contraction behind (ii): for every even n <= N,
   T(n) = n/2 <= n/2 + C1; and along every maximal all-even orbit
   segment starting <= N, s after k steps is <= s0 / 2^k + 2 C1
   (integer form: 2^k s_k <= s0 + 2^(k+1) C1).
6. Lemma B's landing law behind (iii)/(iv): for every odd y <= N,
   T_eps(y) = 2 eps mod 3, both signs.
7. The ghost-set facts consumed by (iv)'s satisfiability leg:
   d_0 = 4, d_{i+1} = ceil(3 d_i / 2) is strictly increasing with
   d_m 4^m >= 4 * 5^m exactly (so d_m >= 4 (5/4)^m), and at
   sampled x the ghost count c = #{i : d_i <= x} satisfies
   4 * 5^(c-1) <= x * 4^(c-1) (the integer form of log-thinness
   c <= log_{5/4}(x/4) + 1).

Exact integer arithmetic only; deterministic. Exit 0 iff all checks
pass. Runtime: ~0.1 s (--quick), ~0.3 s (default = full).
"""

from __future__ import annotations

import itertools
import sys
from typing import Any

from tools import Checker, evidence_parser


def t_b(n: Any, eps: Any) -> Any:
    """One j = 1 shortcut step with offset eps."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


# ------------------------------------------------------------- checks


def check_preimage_laws(checker: Checker, eps: Any, n_max: Any) -> None:
    """Leg 1: dichotomy preimage laws, exhaustive u <= n_max.

    Preimages by brute force: one forward pass over all candidates z <= 2 n_max + 2 (covers both branch types) inverts the map.
    """
    table = {}
    for z in range(1, 2 * n_max + 3):
        table.setdefault(t_b(z, eps), []).append(z)
    ok_zero = ok_unit = ok_odd = True
    for u in range(1, n_max + 1):
        pre = table.get(u, [])
        if u % 3 == 0:
            ok_zero &= pre == [2 * u]
        else:
            want = 1 + (1 if u % 3 == (2 * eps) % 3 else 0)
            ok_unit &= len(pre) == want
            odd_pre = [z for z in pre if z % 2 == 1]
            if u % 3 == (2 * eps) % 3:
                ok_odd &= odd_pre == [(2 * u - eps) // 3]
            else:
                ok_odd &= odd_pre == []
    checker.check(
        f'1. eps={eps:+d}: zero-label u <= {n_max} have exactly the even preimage 2u',
        ok_zero,
    )
    checker.check(
        f'1. eps={eps:+d}: unit-label preimage counts are 1 + [u = 2 eps mod 3]',
        ok_unit,
    )
    checker.check(
        f'1. eps={eps:+d}: odd preimage is (2u - eps)/3 exactly when enabled', ok_odd
    )


def check_ray_exactness(checker: Checker, u0: Any, m_max: Any) -> None:
    """Leg 2: genuine-T ancestors of zero-label u0 by forward iteration equal the even ray exactly."""
    if not (u0 % 3 == 0):
        raise AssertionError('check failed: u0 % 3 == 0')
    attractor = {1, 2}
    anc = set()
    for z in range(1, m_max + 1):
        w = z
        while True:
            if w == u0:
                anc.add(z)
                break
            if w in attractor and u0 not in attractor:
                break
            if w > 64 * max(m_max, u0) ** 2:  # safety; never triggers
                break
            w = t_b(w, 1)
    ray = set()
    p = u0
    while p <= m_max:
        ray.add(p)
        p *= 2
    checker.check(
        f'2. genuine T, u0 = {u0}: ancestor set below '
        f'{m_max} is exactly the even ray '
        f'({len(ray)} points)',
        anc == ray,
    )


def check_count_bound(checker: Checker, u_max: Any) -> None:
    """Leg 3: repaired count bound on zero-label roots u < u_max.

    Ray counts are exact (ray = {2^j u}, both signs: E(u) = 2u); C1 = 1, s = id.
    """
    ok = True
    for u in range(3, u_max, 3):
        for x in (u, 2 * u + 1, 16 * u, u * u + 5):
            c = 0
            p = u
            while p <= x:
                c += 1
                p *= 2
            # c <= log2(x/(u-2)) + 1  <=>  2^(c-1) (u-2) <= x
            ok &= 2 ** (c - 1) * (u - 2) <= x
    checker.check(
        f'3. repaired count bound 2^(c-1)(u-2) <= x on '
        f'zero-label u < {u_max}, sampled x >= s(u) '
        '(ray identical for both signs)',
        ok,
    )


def check_repair_load_bearing(checker: Checker) -> None:
    """Leg 4: the pre-repair inequality fails at u = 6, x = 1."""
    u, x = 6, 1
    anc_below_x = [z for z in (6, 12, 24, 48) if z <= x]
    checker.check('4. u = 6, x = 1: no ancestors of size <= 1', anc_below_x == [])
    # count 0 <= log2(x/(u-2)) + 1  <=>  2x >= u - 2: must FAIL
    checker.check(
        '4. u = 6, x = 1: unrestricted bound fails '
        '(0 <= -1 is false; range x >= s(u) load-bearing)',
        not (2 * x >= u - 2),
    )


def check_even_contraction(checker: Checker, n_max: Any) -> None:
    """Leg 5: Ax2 contraction behind (ii), genuine T."""
    c1 = 1
    ok_step = all(t_b(n, 1) <= n // 2 + c1 for n in range(2, n_max + 1, 2))
    checker.check(
        f'5. even step contracts: T(n) <= n/2 + C1 for even n <= {n_max}', ok_step
    )
    ok_tail = True
    for n in range(1, n_max + 1):
        s0, w, k = n, n, 0
        while w % 2 == 0:
            w, k = w // 2, k + 1
            # s_k <= s0/2^k + 2 C1  <=>  2^k s_k <= s0 + 2^(k+1) C1
            ok_tail &= 2**k * w <= s0 + 2 ** (k + 1) * c1
    checker.check(
        f'5. all-even segments contract: 2^k s_k <= '
        f's0 + 2^(k+1) C1 for all starts <= {n_max}',
        ok_tail,
    )


def check_landing_law(checker: Checker, eps: Any, n_max: Any) -> None:
    """Leg 6: Lemma B -- odd steps land unit-label 2 eps mod 3."""
    ok = all(t_b(y, eps) % 3 == (2 * eps) % 3 for y in range(1, n_max + 1, 2))
    checker.check(f'6. eps={eps:+d}: T(y) = 2 eps mod 3 for every odd y <= {n_max}', ok)


def check_ghost_set(checker: Checker, d_cap: Any) -> None:
    """Leg 7: ghost-ray facts for (iv)'s satisfiability leg."""
    sizes = [4]
    while sizes[-1] <= d_cap:
        d = sizes[-1]
        sizes.append((3 * d + 1) // 2)  # ceil(3d/2)
    mono = all(b > a for a, b in itertools.pairwise(sizes))
    checker.check('7. ghost sizes strictly increase', mono)
    grow = all(d * 4**m >= 4 * 5**m for m, d in enumerate(sizes))
    checker.check('7. ghost growth d_m 4^m >= 4 * 5^m (so d_m >= 4 (5/4)^m)', grow)
    ok_thin = True
    for x in (4, 100, 10**4, d_cap):
        c = sum(1 for d in sizes if d <= x)
        # c <= log_{5/4}(x/4) + 1  <=>  4 * 5^(c-1) <= x * 4^(c-1)
        ok_thin &= 4 * 5 ** (c - 1) <= x * 4 ** (c - 1)
    checker.check(
        '7. ghost count is log-thin: 4 * 5^(c-1) <= x * 4^(c-1) at sampled x', ok_thin
    )


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L98 (BX2 ancestry structure): dichotomy preimage '
        'laws, ray exactness, the repaired count bound and its '
        'load-bearing range, the Ax2 contraction, the landing law, '
        'and the ghost-set facts.'
    ).parse_args()
    quick = arguments.quick
    n_max = 10**3 if quick else 10**4
    m_max = 10**3 if quick else 10**4
    u_sweep = 300 if quick else 900
    d_cap = 10**6 if quick else 10**9

    checker = Checker()
    for eps in (1, -1):
        check_preimage_laws(checker, eps, n_max)
    for u0 in (6, 12, 21):
        check_ray_exactness(checker, u0, m_max)
    check_count_bound(checker, u_sweep)
    check_repair_load_bearing(checker)
    check_even_contraction(checker, n_max)
    for eps in (1, -1):
        check_landing_law(checker, eps, n_max)
    check_ghost_set(checker, d_cap)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
