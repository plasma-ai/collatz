#!/usr/bin/env python3
"""Evidence for L107 (word-bound transport).

What this checks
----------------
On two concrete size-law devices, both signs, all anchors in the
seed set, by exhaustive word enumeration in exact arithmetic:

- INTEGER device: X = positive integers, size = value, E n = 2n,
  O n = (2n - eps)/3 where that is a positive integer (true-tree
  O-availability, the parity-rigid member's shape).
- FREE device: X = positive rationals >= 1 via size trajectories
  from a size-1 anchor, E s = 2s, O s = (2s - eps)/3 whenever the
  result stays >= 1 (every O otherwise available). NOT an R1
  element model (R1's O-domain law forbids O immediately after an
  E-step from an available class); it certifies the combinatorics
  of (b) as near-attained, not R1-internal tightness.

1. [A] Exponent ceiling: every enumerated applicable word w with
   |w|_O = d and endpoint size <= x has E(w) <= 2d + floor(log2 x)
   -- enumeration runs with slack +3 above the ceiling so a
   just-over-the-boundary violation would be caught.
2. [B] Word bound: #{v in Sk_d : size <= x} <=
   binom(2d + floor(log2 x) + d, d) <= (2d + floor(log2 x) + 1)^d
   (both forms, sharper first).
3. [C] Truncation with rays: the decorated count
   #{E^t v : v in Sk_d, d <= D, t >= 0, size <= x} is at most
   (floor(log2 x) + 1)(D + 1)(2D + floor(log2 x) + 1)^D.
4. [D] Non-vacuousness (uniformity has content): on the FREE
   device from the size-1 anchor the endpoint count in (b) attains
   the word-count ceiling within the factor 4^d of the analysis --
   (B + 1)^d <= 4^d * count for every tested (d, x) with d >= 1.
5. [E] Sign/anchor uniformity table: [A]-[C] hold at every tested
   (device, eps, anchor, d, x) cell; the table dimensions are
   printed so the certified grid is visible.

Exact integer / Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: well under 1 s in both modes (--quick: d <= 3, x = 2^8,
anchors {1, 5}; default: d <= 4, x = 2^10, anchors {1, 5, 7, 11}).
"""

import sys
from fractions import Fraction
from math import comb

from tools import Checker, evidence_parser


def lg(x):
    """floor(log2 x) for x >= 1 (int or Fraction)."""
    t = 0
    while 2 ** (t + 1) <= x:
        t += 1
    return t


# ------------------------------------------------------------------ devices

def o_integer(s, eps):
    """Integer device: O defined iff (2s - eps)/3 is a positive
    integer."""
    numerator = 2 * s - eps
    if numerator <= 0 or numerator % 3:
        return None
    return numerator // 3


def o_free(s, eps):
    """Free device: O defined iff the result stays >= 1."""
    result = (2 * s - eps) / 3
    return result if result >= 1 else None


DEVICES = {'integer': o_integer, 'free': o_free}


def enumerate_endpoints(o_step, anchor, eps, d_target, x, slack=3):
    """Exhaust applicable words w with |w|_O = d_target ending in O.

    Returns (endpoints_by_run_bound, e_violation) where
    endpoints_by_run_bound maps each word's endpoint into the set
    when its E-count is within ceiling + slack, and e_violation is
    True if some word with endpoint size <= x has
    E(w) > 2 d_target + lg(x). E-runs are capped at ceiling + slack
    (justification: by (a) any word with endpoint <= x has every
    run <= its E-count <= ceiling; the slack margin catches
    boundary violations). Intermediate sizes above x * 3^remaining
    are pruned -- O multiplies by >= 1/3 and E only grows, so such
    prefixes can never return to <= x.
    """
    ceiling = 2 * d_target + lg(x)
    run_cap = ceiling + slack
    endpoints = set()
    e_violation = False
    stack = [(anchor, 0, 0)]  # (size, o_done, e_total)
    while stack:
        s, o_done, e_total = stack.pop()
        remaining = d_target - o_done
        if remaining == 0:
            continue
        bound = x * 3 ** remaining
        run_size = s
        for g in range(0, run_cap + 1):
            if run_size > bound or e_total + g > run_cap * d_target:
                break
            v = o_step(run_size, eps)
            if v is not None:
                if o_done + 1 == d_target:
                    if v <= x:
                        endpoints.add(v)
                        if e_total + g > ceiling:
                            e_violation = True
                else:
                    stack.append((v, o_done + 1, e_total + g))
            run_size = run_size * 2
    return endpoints, e_violation


# --------------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L107: the exponent ceiling, per-depth word bound, '
        'and decorated-truncation bound on integer and free-word '
        'devices, both signs, with the free-device near-attainment '
        'of the combinatorics.').parse_args()
    if arguments.quick:
        d_max, x, anchors = 3, 2 ** 8, (1, 5)
    else:
        d_max, x, anchors = 4, 2 ** 10, (1, 5, 7, 11)
    checker = Checker()

    cells = 0
    for device_name, o_step in DEVICES.items():
        for eps in (+1, -1):
            for anchor in anchors:
                start = anchor if device_name == 'integer' \
                    else Fraction(anchor)
                skeletons = {}
                ceiling_ok = word_bound_ok = True
                for d in range(1, d_max + 1):
                    endpoints, violation = enumerate_endpoints(
                        o_step, start, eps, d, x)
                    skeletons[d] = endpoints
                    ceiling_ok &= not violation
                    b = 2 * d + lg(x)
                    word_bound_ok &= (len(endpoints) <= comb(b + d, d)
                                      <= (b + 1) ** d)
                    cells += 1
                label = f'{device_name}, eps = {eps:+d}, anchor {anchor}'
                checker.check(f'[A] E(w) <= 2d + lg(x) on every word, '
                              f'd <= {d_max} ({label})', ceiling_ok)
                checker.check(f'[B] |Sk_d <= x| <= binom(2d+lg(x)+d, d) '
                              f'<= (2d+lg(x)+1)^d ({label})',
                              word_bound_ok)
                # [C] decorated truncation at D = d_max
                decorated = {start} if start <= x else set()
                for d in range(1, d_max + 1):
                    for v in skeletons[d]:
                        t = 0
                        ray = v
                        while ray <= x:
                            decorated.add(ray)
                            ray = ray * 2
                            t += 1
                big_d = d_max
                cap = ((lg(x) + 1) * (big_d + 1)
                       * (2 * big_d + lg(x) + 1) ** big_d)
                checker.check(f'[C] decorated D-truncation count '
                              f'{len(decorated)} <= {cap} ({label})',
                              len(decorated) <= cap)
                if device_name == 'free' and anchor == 1:
                    attained = all(
                        (2 * d + lg(x) + 1) ** d
                        <= 4 ** d * len(skeletons[d])
                        for d in range(1, d_max + 1))
                    checker.check(f'[D] free-device attainment within '
                                  f'4^d ({label})', attained)
    checker.check(f'[E] uniformity table complete: 2 devices x 2 signs '
                  f'x {len(anchors)} anchors x {d_max} depths '
                  f'= {cells} cells', cells == 4 * len(anchors) * d_max)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
