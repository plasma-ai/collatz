#!/usr/bin/env python3
"""Evidence for L152 (straggler nonemptiness).

What this checks
----------------
1. [A] Off-lattice factor certificates: every decision threshold of
   the node u0 = 5 (selector, A-cut, B-cut, branch exponents
   m = 1..60) is, in lowest terms, NOT of the form 3^a 2^s -- after
   stripping all factors 2 and 3 from numerator and denominator, a
   nontrivial factor remains (it always contains the 5 of Lemma A).
2. [B] Separation: the fertile pivot r0 = r_sel(5,3) = 13/10 and the
   sterile pivot r0' = r_sel(5,1) = 6/5 each differ from every other
   threshold with m <= 60; the minimum distance from r0 is exactly
   1/40 (attained by r_sel(5,5) = 53/40). Tail bands: the m > 60
   selector band ((4/3)(1 - 2^-60/5), 4/3) and the A-/B-cut bands
   below 16/9 and 2 are checked disjoint from each construction
   window per depth (the load-bearing assert of _proof.md sec 3(2)).
3. [C] Fertile construction, per depth b: build AVOID (depth-b
   lattice rationals + all thresholds m <= 60 except r0), take the
   window around r0, choose the least K >= 120 with
   5 * 2^K * min-halfwidth > 6, realize N1 < N2 astride r0, and then
   RECOMPUTE everything from the raw integers with no threshold
   shortcuts: K(5,x_i), T, kappa, every depth-b bucket bit (exact
   integer comparisons), and the full child tuple (v_t mod 9,
   K-drop, T' mod 3, kappa', B1(v_t), eps(v_t), sterility) for every
   t in the window. Checks: keys agree bit for bit; exactly branch
   t = 1 differs; its K-drops are (2, 1); v_1 = 13 is fertile; the
   sterile counts agree.
4. [D] Sterile construction, per depth b: same chain at t0 = 0
   (pivot 6/5, v_0 = 3 sterile), K-drops (0, -1).

Exact integer / Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: well under 1 s in both modes (--quick: depths b = 1..8;
default: b = 1..30, 487 checks).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# --------------------------------------------------------------- node calculus
# C-map backward-tree conventions of the claim statement: x >= 2,
# N = 3x + 1, odd unit u, eps(u) = 2 iff u == 1 (mod 3) else 1,
# children v_t = (2^(eps+2t) u - 1)/3.

U0 = 5
M_LIST = 60  # explicit threshold list bound; tail bands cover m > 60


def eps(u: Any) -> Any:
    """Compute eps."""
    return 2 if u % 3 == 1 else 1


def big_k(u: Any, n: Any) -> Any:
    """K(u, x) = max{k >= 0 : 2^k u <= N}, from raw integers."""
    k = 0
    while (u << (k + 1)) <= n:
        k += 1
    return k


def window_t(k: Any, e: Any) -> Any:
    """T from the kappa identity: #{t >= 0 : e + 2t <= K}."""
    return (k - e) // 2 + 1 if k >= e else 0


def floor_log2_pow3(bp: Any) -> Any:
    """F with 2^f <= 3^bp < 2^(f+1), by exact comparison."""
    p3 = 3**bp
    f = 0
    while (1 << (f + 1)) <= p3:
        f += 1
    return f


def bucket_bits(u: Any, n: Any, k: Any, depth: Any) -> Any:
    """Depth-b pure-lattice bucket B_b: 2b integer-comparison bits frac >= frac(+b' log2 3) and frac >= frac(-b' log2 3)."""
    bits = []
    for bp in range(1, depth + 1):
        f = floor_log2_pow3(bp)
        p3 = 3**bp
        bits.append(p3 * (u << k) <= (n << f))  # frac >= frac(+bp log2 3)
        bits.append((u << (k + f + 1)) <= p3 * n)  # frac >= frac(-bp log2 3)
    return tuple(bits)


def child_tuple(u: Any, t: Any, n: Any, k_parent: Any) -> Any:
    """Full one-generation tuple of branch t, from raw integers: (v mod 9, K-drop, T' mod 3, kappa', B1(v), eps(v), sterile)."""
    m = eps(u) + 2 * t
    v = ((u << m) - 1) // 3
    kv = big_k(v, n)
    if v % 3 != 0:
        ev = eps(v)
        tv = window_t(kv, ev)
        kap = kv - ev - 2 * (tv - 1) if tv >= 1 else None
        tv_mod = tv % 3
    else:
        ev, kap, tv_mod = None, None, None  # window data undefined for sterile
    b1 = bucket_bits(v, n, kv, 1)
    return (v % 9, k_parent - kv, tv_mod, kap, b1, ev, v % 3 == 0)


# ---------------------------------------------------------------- thresholds


def thresholds(u: Any, m: Any) -> Any:
    """The three decision-threshold rationals of branch exponent m, normalized into [1, 2): selector, A-cut, B-cut."""
    base = Fraction((u << m) - 1, u << m)  # 1 - 2^-m / u
    out = []
    for r in (Fraction(4, 3) * base, Fraction(16, 9) * base, 2 * base):
        while r < 1:
            r *= 2
        while r >= 2:
            r /= 2
        out.append(r)
    return out


def threshold_list(u: Any, m_max: Any) -> Any:
    """All decision thresholds with m <= m_max, deduplicated.

    Only realizable branch exponents m = eps(u) + 2t occur.
    """
    seen = set()
    for m in range(eps(u), m_max + 1, 2):
        for r in thresholds(u, m):
            seen.add(r)
    return sorted(seen)


def strip_23(n: Any) -> Any:
    """Strip all factors 2 and 3 from a positive integer."""
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def lattice_rationals(depth: Any) -> Any:
    """Depth-b lattice cut points as rationals in [1, 2)."""
    out = set()
    for bp in range(1, depth + 1):
        f = floor_log2_pow3(bp)
        out.add(Fraction(3**bp, 1 << f))
        out.add(Fraction(1 << (f + 1), 3**bp))
    return out


# -------------------------------------------------------------- construction


def build_window(depth: Any, pivot: Any) -> Any:
    """AVOID set and the open window (r_lo, r_hi) around the pivot."""
    avoid = lattice_rationals(depth) | set(threshold_list(U0, M_LIST))
    avoid.discard(pivot)
    # 2^frac ranges over [1, 2), so the window is bounded by the
    # ends of that interval when AVOID is empty on a side
    r_lo = max((r for r in avoid if r < pivot), default=Fraction(1))
    r_hi = min((r for r in avoid if r > pivot), default=Fraction(2))
    return r_lo, r_hi


def realize(k: Any, lo: Any, hi: Any) -> Any:
    """Least N == 1 (mod 3) with lo < N/(5 * 2^K) < hi (Lemma B)."""
    left = Fraction(5 * (1 << k)) * lo
    n = left.numerator // left.denominator + 1
    while n % 3 != 1 or not (left < n):
        n += 1
    if not (Fraction(n) < Fraction(5 * (1 << k)) * hi):
        raise AssertionError('check failed: Fraction(n) < Fraction(5 * (1 << k)) * hi')
    return n


def construct(
    depth: Any, pivot: Any, t0: Any, expected_drops: Any, checker: Checker, tag: Any
) -> None:
    """Run the full per-depth construction and recompute everything from raw integers; book the checks under the given tag."""
    r_lo, r_hi = build_window(depth, pivot)
    half = min(pivot - r_lo, r_hi - pivot)
    k = 120
    while Fraction(5 * (1 << k)) * half <= 6:
        k += 1
    # tail-band disjointness (_proof.md sec 3(2)): the m > 60 selector
    # band floor must clear the window ceiling (A-/B-bands are higher)
    band_floor = Fraction(4, 3) * Fraction(5 * (1 << M_LIST) - 1, 5 * (1 << M_LIST))
    checker.check(f'{tag} b={depth}: tail bands clear window', band_floor > r_hi)
    n1 = realize(k, r_lo, pivot)
    n2 = realize(k, pivot, r_hi)
    ok_pair = n1 != n2 and n1 % 3 == 1 and n2 % 3 == 1
    checker.check(f'{tag} b={depth}: distinct realized pair', ok_pair)

    # recompute both nodes from raw integers
    keys, tuples = [], []
    for n in (n1, n2):
        kk = big_k(U0, n)
        tt = window_t(kk, eps(U0))
        kap = kk - eps(U0) - 2 * (tt - 1)
        keys.append((U0 % 27, tt, kap, bucket_bits(U0, n, kk, depth)))
        tuples.append([child_tuple(U0, t, n, kk) for t in range(tt)])
        checker.check(f'{tag} b={depth}: realized K as chosen', kk == k)
    checker.check(f'{tag} b={depth}: full depth-b keys agree', keys[0] == keys[1])
    diff = [t for t in range(len(tuples[0])) if tuples[0][t] != tuples[1][t]]
    checker.check(f'{tag} b={depth}: exactly branch t={t0} differs', diff == [t0])
    drops = (tuples[0][t0][1], tuples[1][t0][1])
    checker.check(
        f'{tag} b={depth}: K-drops are {expected_drops}', drops == expected_drops
    )
    sterile = [sum(1 for tup in side if tup[6]) for side in tuples]
    checker.check(f'{tag} b={depth}: sterile counts agree', sterile[0] == sterile[1])


# --------------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L152: per-depth pure-lattice straggler nonemptiness '
        'by explicit key-equal witness pairs at u0 = 5.'
    ).parse_args()
    depth_max = 8 if arguments.quick else 30
    checker = Checker()

    # [A] off-lattice factor certificates
    listed = threshold_list(U0, M_LIST)
    off = all(
        strip_23(r.numerator) != 1 or strip_23(r.denominator) != 1 for r in listed
    )
    checker.check(
        f'[A] all thresholds m<=60 are off-lattice ({len(listed)} reduced rationals)',
        off,
    )
    carries5 = all(r.denominator % 5 == 0 for r in listed)
    checker.check(
        '[A] every reduced threshold denominator carries the factor 5 of Lemma A',
        carries5,
    )

    # [B] separation of both pivots
    r0 = Fraction(13, 10)
    r0p = Fraction(6, 5)
    checker.check('[B] r0 = r_sel(5,3) = 13/10', thresholds(U0, 3)[0] == r0)
    checker.check("[B] r0' = r_sel(5,1) = 6/5", thresholds(U0, 1)[0] == r0p)
    others = [r for r in listed if r != r0]
    checker.check(
        '[B] r0 distinct from all other thresholds m<=60',
        len(others) == len(listed) - 1,
    )
    checker.check(
        '[B] min distance from r0 is 1/40 (at 53/40)',
        min(abs(r - r0) for r in others) == Fraction(1, 40)
        and Fraction(53, 40) in others,
    )
    checker.check(
        "[B] r0' distinct from all other thresholds m<=60",
        sum(1 for r in listed if r == r0p) == 1,
    )

    # [C] fertile pairs, [D] sterile pairs
    for b in range(1, depth_max + 1):
        construct(b, r0, 1, (2, 1), checker, '[C] fertile')
    for b in range(1, depth_max + 1):
        construct(b, r0p, 0, (0, -1), checker, '[D] sterile')

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
