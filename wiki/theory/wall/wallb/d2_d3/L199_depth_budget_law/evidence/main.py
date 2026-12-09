#!/usr/bin/env python3
"""Evidence for L199 (the depth-budget law).

What this checks (exact arithmetic; q = 3, T(x) = (3x+1)/2 for odd x,
x/2 for even x):

1. BIJECTION LEMMA instances: for (k, d) in {(6, 4), (10, 6),
   (12, 4)}, the map x mod 2^(k+d) |-> (parity word of the k-window
   from x, T^k(x) mod 2^d) is a bijection Z/2^(k+d) -> {0,1}^k x
   Z/2^d — checked exhaustively (all 2^(k+d) classes yield distinct
   pairs; counting makes distinctness equivalent to bijectivity).
2. BUDGET BOUNDARY (the restated form): every class mod 2^(k+d)
   meets the scale window [2^(n-1), 2^n) iff k + d <= n - 1; classes
   with k + d > n - 1 contribute at most one member per scale.
   Checked exhaustively at n in {10, 12} for moduli spanning the
   boundary (k + d in {n-2, n-1, n, n+2}).
3. THE BOUNDARY COUNTEREXAMPLE (why the law is stated with
   "guaranteed membership at every scale" and not "no members"):
   the anchor class C_n = {x == 2^n - 1 mod 2^n} class-guarantees
   the word 1^(n-1) AND an odd endpoint (k + d = n > n - 1), and has
   EXACTLY ONE member (2^n - 1) in [2^(n-1), 2^n) at every scale —
   checked for n in 8..16 (uniqueness exhaustive at n <= 12, by
   class arithmetic above; word/endpoint guarantee checked on lifts);
   and the excess is UNBOUNDED: the mod 2^(n+e) variant of the same
   class pins word 1^(n-1) + endpoint mod 2^(e+1) (k + d = n + e,
   excess (k + d) - (n - 1) = e + 1 arbitrary) while still holding
   its one member per scale — checked at n = 12, e in {5, 12}.
4. HORIZON: under s1 with c = 1 the window at scale n is k0 = n - 1
   (asserted via the exact schedule at the interval endpoints), so a
   class guaranteeing the whole word plus endpoint depth d needs
   k0 + d = n - 1 + d <= n - 1, i.e. d = 0: class-guaranteed
   families have zero depth budget.
5. SPORADIC CENSUS (the fence): exhaustive endpoint-depth counts
   (depth = nu2(T^(n-1)(x) + 1)) over [2^(n-1), 2^n) at
   n in {16, 18, 20}; the n = 18 histogram starts 65359, 33018,
   16395 (consistent with the 2^(n-1-d) heuristic — heuristic, not
   exact) and one member reaches depth 15 = k0 - 2. --quick runs
   n in {16, 18} only (drops n = 20); full < 60 s.
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored fresh-core slice (trimmed to this claim's checks): map, nu2,
# window word + endpoint, the exact s1 schedule. Re-derivation of the
# door-2 shared window calculus; the instrument's agreement with the
# canonical evaluator is L195's claim.
# ----------------------------------------------------------------------


def nu2(n: Any) -> Any:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    return (n & -n).bit_length() - 1


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def word_and_end(x0: Any, k: Any) -> Any:
    """Compute word and end."""
    x = x0
    bits = []
    for _ in range(k):
        bits.append('1' if x & 1 else '0')
        x = t_map(x)
    return ''.join(bits), x


def s1_window(x: Any, p: Any, q: Any) -> Any:
    """Compute s1 window."""
    if not (x >= 1 and p >= 1 and q >= 1):
        raise AssertionError('check failed: x >= 1 and p >= 1 and q >= 1')
    xb = x.bit_length() - 1
    K = max((p * xb) // q, 0)
    xp = x**p
    while (1 << ((K + 1) * q)) <= xp:
        K += 1
    while K > 0 and (1 << (K * q)) > xp:
        K -= 1
    if not ((1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp):
        raise AssertionError(
            'check failed: (1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp'
        )
    return K


def main() -> None:
    """Run the evidence verification suite."""
    args = evidence_parser(
        'Verify L199 (depth-budget law): bijection lemma instances, '
        'the restated budget boundary (guaranteed membership at every '
        'scale iff k + d <= n - 1) with the anchor-class boundary '
        'counterexample, the c = 1 horizon corollary input, and the '
        'exhaustive sporadic deep-ender census.'
    ).parse_args()
    checker = Checker()
    quick = getattr(args, 'quick', False)

    # -- 1. bijection instances
    for k, d in ((6, 4), (10, 6), (12, 4)):
        mod = 1 << (k + d)
        seen = set()
        for r in range(mod):
            w, end = word_and_end(r + mod, k)  # r + mod: same class,
            seen.add((w, end & ((1 << d) - 1)))  # avoids tiny orbits
        checker.check(
            f'bijection instance (k, d) = ({k}, {d}): all 2^{k + d} '
            'classes yield distinct (word, endpoint mod 2^d) pairs',
            len(seen) == mod,
        )

    # -- 2. budget boundary, exhaustively across the boundary
    for n in (10, 12):
        lo, hi = 1 << (n - 1), 1 << n
        for kd in (n - 2, n - 1, n, n + 2):
            mod = 1 << kd
            per_class = [0] * mod
            for x in range(lo, hi):
                per_class[x % mod] += 1
            all_meet = all(c >= 1 for c in per_class)
            max_members = max(per_class)
            if kd <= n - 1:
                checker.check(
                    f'boundary n = {n}, k + d = {kd} <= n - 1: every '
                    'class mod 2^(k+d) meets [2^(n-1), 2^n)',
                    all_meet and max_members == (hi - lo) // mod,
                )
            else:
                checker.check(
                    f'boundary n = {n}, k + d = {kd} > n - 1: not '
                    'every class meets the scale window, and no class '
                    'has more than ONE member (sporadic, not '
                    'class-forced)',
                    not all_meet and max_members == 1,
                )

    # -- 3. the anchor-class boundary counterexample
    ok_all = True
    for n in range(8, 17):
        lo, hi = 1 << (n - 1), 1 << n
        x_star = (1 << n) - 1
        # exactly one member of {x == 2^n - 1 mod 2^n} in the window
        members = [
            x for x in (x_star - (1 << n), x_star, x_star + (1 << n)) if lo <= x < hi
        ]
        ok = members == [x_star]
        # the class GUARANTEES word 1^(n-1) and odd endpoint: check on
        # lifts (every class member, any scale, shares the data)
        for j in (0, 1, 2, 5):
            x = x_star + j * (1 << n)
            w, end = word_and_end(x, n - 1)
            ok = ok and w == '1' * (n - 1) and end % 2 == 1
        ok_all = ok_all and ok
    checker.check(
        'anchor class C_n = {x == 2^n - 1 mod 2^n} guarantees word '
        '1^(n-1) + odd endpoint (k + d = n > n - 1) with exactly one '
        'member per scale window, n = 8..16 — the boundary case is '
        'one-member, not empty',
        ok_all,
    )

    # -- 3b. the excess is unbounded: mod 2^(n+e) variant of the same
    # class pins word 1^(n-1) + endpoint mod 2^(e+1), so
    # (k + d) - (n - 1) = e + 1 with e arbitrary, still one member
    ok_all = True
    n = 12
    lo, hi = 1 << (n - 1), 1 << n
    x_star = (1 << n) - 1
    for e in (5, 12):
        mod = 1 << (n + e)
        # modulus exceeds the window width: at most one member; the
        # anchor itself is in-window, so exactly one
        members = [x for x in range(x_star % mod, hi, mod) if x >= lo]
        ok = members == [x_star]
        # lifts share word 1^(n-1) AND endpoint congruence mod 2^(e+1)
        w0, end0 = word_and_end(x_star, n - 1)
        for j in (1, 3):
            w, end = word_and_end(x_star + j * mod, n - 1)
            ok = ok and w == w0 == '1' * (n - 1)
            ok = ok and (end - end0) % (1 << (e + 1)) == 0
        ok_all = ok_all and ok
    checker.check(
        'excess unbounded: the mod 2^(n+e) variant class-guarantees '
        'word 1^(n-1) + endpoint mod 2^(e+1) (excess e + 1) and still '
        'holds exactly one member per scale — n = 12, e in {5, 12}',
        ok_all,
    )

    # -- 4. horizon input: s1 window at c = 1 is k0 = n - 1 at scale n
    ok = True
    for n in (16, 18, 20, 40):
        lo, hi = 1 << (n - 1), (1 << n) - 1
        ok = ok and s1_window(lo, 1, 1) == n - 1
        ok = ok and s1_window(hi, 1, 1) == n - 1
    checker.check(
        's1 at c = 1: k(x) = floor(log2 x) = n - 1 across '
        '[2^(n-1), 2^n) (endpoints asserted at n = 16, 18, 20, 40) — '
        'zero depth budget for class-guaranteed families',
        ok,
    )

    # -- 5. sporadic census (exhaustive at the committed scales)
    scales = (16, 18) if quick else (16, 18, 20)
    for n in scales:
        k0 = n - 1
        hist = {}
        for x0 in range(1 << (n - 1), 1 << n):
            end = x0
            for _ in range(k0):
                end = t_map(end)
            dpt = nu2(end + 1) if end != 0 else -1
            hist[dpt] = hist.get(dpt, 0) + 1
        if n == 18:
            checker.check(
                'census n = 18 histogram leads 65359, 33018, 16395 '
                '(consistent with the 2^(n-1-d) heuristic) and one '
                'member reaches depth 15 = k0 - 2',
                hist.get(0) == 65359
                and hist.get(1) == 33018
                and hist.get(2) == 16395
                and hist.get(15) == 1
                and max(hist) == 15,
            )
        else:
            total = sum(hist.values())
            checker.check(
                f'census n = {n}: exhaustive over 2^{n - 1} members, '
                'deep-ending members exist (max depth '
                f'{max(hist)} >= 10)',
                total == 1 << (n - 1) and max(hist) >= 10,
            )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
