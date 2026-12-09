#!/usr/bin/env python3
"""Evidence for L37 (the (v,t)-transition structure).

Notation: for odd m, t(m) = v2(m+1) (trailing 1-bits for m > 0;
undefined at m = -1); for the Syracuse map Syr(n) = (a*n+b)/2^{v(n)}
with v(n) = v2(a*n+b), the Collatz case is (a,b) = (3,1).

What this checks
----------------
1. Reading classes (i): t(m) = t' iff m = 2^{t'} - 1 (mod 2^{t'+1}),
   forward and uniqueness, for all odd |m| < B1 and t' <= 16; -1
   matches no reading class.
2. Spine and branch (ii)+(iii), map (3,1): for all odd |n| < B2
   (n != -1): t(n) >= 2 implies v(n) = 1 and t(Syr(n)) = t(n) - 1;
   t(n) = 1 iff n = 1 (mod 4) iff v(n) >= 2.
3. Landing classes (iv), forward: every odd n with |n| < B3 lies in
   the class the formula a*n = 2^{v+t'} - 2^v - b (mod 2^{v+t'+1})
   names for its own (v, t') -- on (3,1), (3,-1), (5,1).
4. Landing classes (iv), converse: for v, t' <= 6, every member with
   |n| < B3 of the named class has exactly v(n) = v, t(Syr(n)) = t'
   (map (3,1), both signs).
5. The v = 1 column (iv): for t' <= 10 the class of (1, t') is
   exactly (2^{t'+1} - 1 mod 2^{t'+2}), the reading class
   {t(n) = t' + 1}.
6. Partition (v): exact member counts 2^{K-(v+t'+1)} in [1, 2^K) at
   K = 12 for v, t' <= 4; every positive odd n < 2^D lies in exactly
   one landing class of depth <= D (D = 13), the class of its own
   symbols; every negative odd -2^D < n < 0 lies in exactly one
   class of depth <= D unless Syr(n) = -1 -- and the exceptions are
   exactly n = -(2^v+1)/3 for odd v (including the fixed point -1),
   which lie in NO landing class.
7. Spine scope (ii, characterization): the exact spine holds on
   (3,1), (5,3), (7,5), (9,7) (a-b = 2) for all odd 3 <= n < 4096;
   witnesses against every other scope: (5,1) has v(3) = 4 != 1;
   (5,-1) lands t' = 3, 2, 4 from n = 3, 11, 19; (7,1) lands
   t' = 2, 3 from n = 3, 11; (9,-1) jumps t: 3 -> 5 at n = 7.
   Systematic scan: every odd map 3 <= a <= 9, |b| <= 9, b odd,
   a - b != 2 admits a spine counterexample below 4096.
8. Mutation falsifiability: the leg-3 scan MUST catch (A) a landing
   class formula with the residue shifted by the modulus half and
   (B) the constant-drop claim asserted on (7,1) -- proving the
   harness detects a false transition structure.

Exact integer arithmetic only. Deterministic. Exit 0 iff all checks
pass.

Runtime: ~0.05 s (--quick), ~0.2 s (default = full).
"""

from __future__ import annotations

import sys
from typing import Any

COLLATZ = (3, 1)


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) undefined')
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def t_of(m: Any) -> Any:
    """t(m) = v2(m+1) for odd m != -1 (both signs)."""
    if m % 2 == 0 or m == -1:
        raise ValueError('t requires odd m != -1')
    return v2(m + 1)


def syr(n: Any, ab: Any = COLLATZ) -> Any:
    """One Syracuse block: returns (Syr(n), v(n))."""
    a, b = ab
    x = a * n + b
    v = v2(x)
    return x // 2**v, v


def landing_class(v: Any, t_next: Any, ab: Any = COLLATZ) -> Any:
    """The class of (iv): returns (r, mod), mod = 2^(v+t'+1), with {odd n : v(n) = v, t(Syr(n)) = t'} = {n = r (mod mod)}."""
    a, b = ab
    mod = 2 ** (v + t_next + 1)
    rhs = (2 ** (v + t_next) - 2**v - b) % mod
    return (rhs * pow(a, -1, mod)) % mod, mod


def odd_range(bound: Any) -> Any:
    """All odd m with 0 < |m| < bound, both signs, excluding -1."""
    for n in range(1, bound, 2):
        yield n
        if n != 1:
            yield -n
    yield -bound + 1  # |m| = bound - 1 negative partner of the last


def spine_holds(ab: Any, bound: Any) -> Any:
    """Exact spine on ab for all odd 3 <= n < bound: t >= 2 => v = 1 and t drops by exactly one.

    Returns first violation or None.
    """
    a, b = ab
    for n in range(3, bound, 2):
        if a * n + b == 0:
            continue  # Syr undefined at this degenerate point
        if t_of(n) >= 2:
            m, v = syr(n, ab)
            if m == -1 or v != 1 or t_of(m) != t_of(n) - 1:
                return n
    return None


def check_reading_classes(bound: Any) -> None:
    """Check reading classes."""
    for m in odd_range(bound):
        t = t_of(m)
        hits = [tp for tp in range(1, 17) if m % 2 ** (tp + 1) == 2**tp - 1]
        want = [t] if t <= 16 else []
        if not (hits == want):
            raise AssertionError(f'(i) fails at m={m}: {hits} vs {want}')
    hits = [tp for tp in range(1, 17) if (-1) % 2 ** (tp + 1) == 2**tp - 1]
    if not (hits == []):
        raise AssertionError('(i): -1 must match no reading class')


def check_spine_branch(bound: Any) -> None:
    """Check spine branch."""
    for n in odd_range(bound):
        t = t_of(n)
        m, v = syr(n)
        if t >= 2:
            if not (v == 1 and t_of(m) == t - 1):
                raise AssertionError(f'(ii) fails at n={n}')
        else:
            if not (n % 4 == 1 and v >= 2):
                raise AssertionError(f'(iii) fails at n={n}')
        if t == 1:
            if not (n % 4 == 1 and v >= 2):
                raise AssertionError(f'(iii) fails at n={n}')


def check_landing_forward(bound: Any, mutation: Any = None) -> Any:
    """Every odd n (both signs, symbols defined) lies in the class the formula names for its own (v, t').

    With a mutation, returns the number of mismatches on (3,1) instead of asserting.
    """
    mismatches = 0
    for ab in ((3, 1), (3, -1), (5, 1)):
        if mutation and ab != COLLATZ:
            continue
        for n in odd_range(bound):
            m, v = syr(n, ab)
            if m == -1:
                continue  # landing t' undefined (exception set, leg 6)
            r, mod = landing_class(v, t_of(m), ab)
            if mutation == 'shift':
                r = (r + mod // 2) % mod
            if n % mod != r:
                if mutation:
                    mismatches += 1
                else:
                    raise AssertionError(f'(iv) fails: ab={ab} n={n}')
    return mismatches


def check_landing_converse(bound: Any) -> None:
    """Check landing converse."""
    for v in range(1, 7):
        for t_next in range(1, 7):
            r, mod = landing_class(v, t_next)
            starts = [r if r > 0 else r + mod]
            for n0 in starts:
                for n in range(n0, bound, mod):
                    m, v_got = syr(n)
                    if not (v_got == v and t_of(m) == t_next):
                        raise AssertionError(f'(iv) converse fails at n={n}')
                for n in range(n0 - mod, -bound, -mod):
                    m, v_got = syr(n)
                    if not (m == -1 or (v_got == v and t_of(m) == t_next)):
                        raise AssertionError(f'(iv) converse fails at n={n}')
                    if not (m != -1):
                        raise AssertionError(
                            f'(iv) converse: exception inside a class, n={n}'
                        )


def check_v1_column() -> None:
    """Check v1 column."""
    for t_next in range(1, 11):
        r, mod = landing_class(1, t_next)
        if not ((r, mod) == (2 ** (t_next + 1) - 1, 2 ** (t_next + 2))):
            raise AssertionError(f"v=1 column fails at t'={t_next}")


def check_partition(K: Any, D: Any) -> None:
    """Check partition."""
    for v in range(1, 5):
        for t_next in range(1, 5):
            r, mod = landing_class(v, t_next)
            count = sum(1 for n in range(1, 2**K, 2) if n % mod == r)
            if not (count == 2**K // mod):
                raise AssertionError(f'(v) count fails at ({v},{t_next})')
    classes = [
        (landing_class(v, t_next), v, t_next)
        for v in range(1, D)
        for t_next in range(1, D)
        if v + t_next + 1 <= D
    ]
    exceptions = {-(2**v + 1) // 3 for v in range(1, D + 2, 2) if (2**v + 1) % 3 == 0}
    for n in odd_range(2**D):
        hits = [(v, t_next) for ((r, mod), v, t_next) in classes if n % mod == r]
        m, v = syr(n)
        if n in exceptions or n == -1:
            continue  # handled below
        if m == -1:
            raise AssertionError(f'(v) unexpected exception at n={n}')
        own = (v, t_of(m))
        want = [own] if sum(own) + 1 <= D else []
        if not (hits == want):
            raise AssertionError(f'(v) partition fails at n={n}')
    for n in sorted(exceptions):
        m, _ = syr(n)
        if not (m == -1):
            raise AssertionError(f'exception set wrong at n={n}')
        hits = [(v, t_next) for ((r, mod), v, t_next) in classes if n % mod == r]
        if not (hits == []):
            raise AssertionError(f'(v): -1-preimage {n} lies in a landing class')


def check_spine_scope(bound: Any) -> None:
    """Check spine scope."""
    for ab in ((3, 1), (5, 3), (7, 5), (9, 7)):
        if spine_holds(ab, bound) is not None:
            raise AssertionError(f'spine fails on {ab}')
    _, v = syr(3, (5, 1))
    if not ((t_of(3), v) == (2, 4)):
        raise AssertionError('witness (5,1) n=3 changed')
    for ab, cases in (((5, -1), {3: 3, 11: 2, 19: 4}), ((7, 1), {3: 2, 11: 3})):
        if not (v2(ab[0] - ab[1]) == 1):
            raise AssertionError('check failed: v2(ab[0] - ab[1]) == 1')
        for n, t_expected in cases.items():
            m, v = syr(n, ab)
            if not (v == 1 and t_of(m) == t_expected):
                raise AssertionError(f'witness {ab} n={n}')
    m, _ = syr(7, (9, -1))
    if not ((t_of(7), t_of(m)) == (3, 5)):
        raise AssertionError('witness (9,-1) n=7 changed')
    for a in range(3, 10, 2):
        for b in range(-9, 10, 2):
            if a - b == 2 or b == 0:
                continue
            if not (spine_holds((a, b), bound) is not None):
                raise AssertionError(f'scan: no spine counterexample on ({a},{b})')


def check_mutations(bound: Any) -> None:
    """Check mutations."""
    if not (check_landing_forward(bound, mutation='shift') > 0):
        raise AssertionError('mutation A undetected: shifted class formula scans clean')
    if not (spine_holds((7, 1), bound) is not None):
        raise AssertionError('mutation B undetected: exact spine scans clean on (7,1)')


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    B1 = 2**12 if quick else 2**15  # reading classes
    B2 = 2**11 if quick else 2**14  # spine/branch
    B3 = 2**12 if quick else 2**15  # landing forward/converse
    K, D = (10, 11) if quick else (12, 13)
    SCAN = 2**10 if quick else 2**12

    check_reading_classes(B1)
    print('1. reading classes (i): forward + uniqueness + (-1) -- OK')
    check_spine_branch(B2)
    print('2. spine and branch (ii)+(iii), both signs -- OK')
    check_landing_forward(B3)
    print('3. landing classes (iv) forward, 3 maps, both signs -- OK')
    check_landing_converse(B3)
    print("4. landing classes (iv) converse, v,t' <= 6, both signs -- OK")
    check_v1_column()
    print('5. v = 1 column is the trailing-ones class -- OK')
    check_partition(K, D)
    print(
        f'6. partition (v): counts at K={K}, uniqueness to depth {D}, '
        'exception set exact -- OK'
    )
    check_spine_scope(SCAN)
    print('7. spine scope: a-b = 2 exactly (witnesses + scan) -- OK')
    check_mutations(SCAN)
    print('8. mutation falsifiability: both mutations detected -- OK')
    print('L37 evidence: ALL GREEN')
    return 0


if __name__ == '__main__':
    sys.exit(main())
