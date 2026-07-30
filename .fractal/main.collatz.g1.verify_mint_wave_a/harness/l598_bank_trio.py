#!/usr/bin/env python3
"""Structurally disjoint exact-integer verifier for pinned claim L598.

This leg is written from the statement, not from the author's controls.

* Frozen solutions are generated landing-depth first.  For each (d', g), the
  equation confines 3^d to the short interval

      2^(d'+g) - (2^g - 1) <= 3^d < 2^(d'+g),

  so a bisect over powers of three reconstructs m.  The author instead scans
  (m,d,g) triples in one leg and multiplicative orders of 2 modulo m in the
  other.
* E(D) is evaluated with an exact 133rd-root Newton iteration, not the
  author's doubling/binary search.
* The run-length law is checked on the abstract strict/frozen block ledger,
  not by scanning forward Collatz orbits.
* The required saturation skeletons are replayed one entire anchor hop at a
  time from 2^N-1, 2^N-3, 2^N-5 for N = 50,100,500.

All verdict-bearing arithmetic is integer arithmetic.  Every loop is bounded
by a command-line parameter or by a proved finite bound printed below.  The
mutations are deliberate red controls; each has a named failing input.
"""

from __future__ import annotations

import argparse
from bisect import bisect_left, bisect_right
from dataclasses import dataclass


C10 = 1080**10
EXPECTED_FROZEN = [(1, 1, 1, 1), (1, 2, 3, 1), (3, 3, 4, 1)]
EXPECTED_E = [103, 127, 444, 6_627_434_399]


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def integer_kth_root_newton(n: int, k: int) -> int:
    """Return floor(n^(1/k)) using exact Newton descent."""
    if n < 0 or k < 1:
        raise ValueError("invalid integer-root input")
    if n < 2 or k == 1:
        return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // (x ** (k - 1))) // k
        if y >= x:
            break
        x = y
    while (x + 1) ** k <= n:
        x += 1
    while x**k > n:
        x -= 1
    return x


def exact_E_newton(D: int) -> int:
    """Least s >= 1 with C10*s^133 > 2^(10D), by exact root inversion."""
    if D < 1:
        raise ValueError("D must be positive")
    quotient_floor = (1 << (10 * D)) // C10
    return integer_kth_root_newton(quotient_floor, 133) + 1


def frozen_solutions_landing_first(
    m_max: int, g_max: int, d_max: int
) -> tuple[list[tuple[int, int, int, int]], int]:
    """Exhaust the stated box via landing-depth-first interval inversion.

    Any solution obeys
      2^(d'+g) = 3^d + (2^g-1)/m <= 3^d_max + 2^g_max - 1.
    Hence the returned d'_max is an exhaustive finite bound.
    """
    powers3 = [3**d for d in range(1, d_max + 1)]
    max_sum = powers3[-1] + (1 << g_max) - 1
    max_A = max_sum.bit_length() - 1
    dp_max = max_A - 1  # g >= 1
    solutions: set[tuple[int, int, int, int]] = set()
    for dp in range(1, dp_max + 1):
        for g in range(1, g_max + 1):
            A = dp + g
            two_A = 1 << A
            carry = (1 << g) - 1
            lower = two_A - carry
            upper = two_A - 1
            lo = bisect_left(powers3, lower)
            hi = bisect_right(powers3, upper)
            for index in range(lo, hi):
                d = index + 1
                divisor = two_A - powers3[index]
                if carry % divisor:
                    continue
                m = carry // divisor
                if 1 <= m <= m_max and m % 2 == 1:
                    assert m * (1 << (dp + g)) == powers3[index] * m + carry
                    assert v2(powers3[index] * m - 1) == g
                    solutions.add((m, d, g, dp))
    return sorted(solutions), dp_max


@dataclass(frozen=True)
class Hop:
    x: int
    d: int
    m: int
    g: int
    dp: int
    mp: int
    xp: int


def anchor_hop(x: int) -> Hop:
    if x < 1 or x % 2 == 0:
        raise ValueError("anchor input must be positive and odd")
    d = v2(x + 1)
    m = (x + 1) >> d
    even_exit = 3**d * m - 1
    g = v2(even_exit)
    xp = even_exit >> g
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    return Hop(x=x, d=d, m=m, g=g, dp=dp, mp=mp, xp=xp)


def check_boundary_family(
    failures: list[str], mutation: str | None, hop_count: int
) -> tuple[int, int, int]:
    checked = strict = frozen = 0
    for N in (50, 100, 500):
        for offset in (1, 3, 5):
            x = (1 << N) - offset
            for hop_index in range(hop_count):
                h = anchor_hop(x)
                carry = 0 if mutation == "drop_carry" else (1 << h.g) - 1
                if h.mp * (1 << (h.dp + h.g)) != 3**h.d * h.m + carry:
                    failures.append(
                        "boundary hop identity failed at "
                        f"N={N}, offset={offset}, hop={hop_index}, "
                        f"x={h.x}, actual_carry={(1 << h.g) - 1}"
                    )
                    return checked, strict, frozen
                if h.mp < h.m:
                    strict += 1
                    if h.m - h.mp < 2 or (h.m - h.mp) % 2:
                        failures.append(f"strict odd-bank unit law failed at x={h.x}")
                elif h.mp == h.m:
                    frozen += 1
                    if (1 << (10 * h.dp)) >= C10 * h.d**133:
                        failures.append(f"NBT-F failed on boundary frozen hop x={h.x}")
                checked += 1
                x = h.xp
    return checked, strict, frozen


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m-max", type=int, default=2000)
    parser.add_argument("--g-max", type=int, default=64)
    parser.add_argument("--d-max", type=int, default=400)
    parser.add_argument("--m0-max", type=int, default=199)
    parser.add_argument("--boundary-hops", type=int, default=8)
    parser.add_argument(
        "--mutate",
        choices=(
            "drop_carry",
            "drop_frozen_constant",
            "wrong_e4",
            "weaken_ceiling",
        ),
        default=None,
    )
    args = parser.parse_args()
    if min(
        args.m_max,
        args.g_max,
        args.d_max,
        args.m0_max,
        args.boundary_hops,
    ) < 1:
        raise SystemExit("all bounds must be positive")

    failures: list[str] = []

    solutions, dp_max = frozen_solutions_landing_first(
        args.m_max, args.g_max, args.d_max
    )
    if solutions != EXPECTED_FROZEN:
        failures.append(
            f"frozen solution mismatch: actual={solutions}, expected={EXPECTED_FROZEN}"
        )
    frozen_constant = 1 if args.mutate == "drop_frozen_constant" else C10
    for m, d, g, dp in solutions:
        if (1 << (10 * dp)) >= frozen_constant * d**133:
            failures.append(
                "frozen crash failed at "
                f"(m,d,g,d')={(m, d, g, dp)}, constant={frozen_constant}"
            )
            break

    e_values: list[int] = []
    D = 99
    for _ in range(4):
        D = exact_E_newton(D)
        e_values.append(D)
    expected_e = EXPECTED_E.copy()
    if args.mutate == "wrong_e4":
        expected_e[-1] += 1
    if e_values != expected_e:
        first = next(
            i for i, (actual, expected) in enumerate(zip(e_values, expected_e))
            if actual != expected
        )
        source = 99 if first == 0 else e_values[first - 1]
        failures.append(
            f"E-iterate mismatch at source D={source}: "
            f"actual={e_values[first]}, expected={expected_e[first]}"
        )

    crossover_98 = C10 * 98**133 > (1 << 980)
    crossover_99 = C10 * 99**133 <= (1 << 990)
    persistence = 100**133 < 1024 * 99**133
    if not (crossover_98 and crossover_99 and persistence):
        failures.append("global E(D)>D crossover certificate failed at 98/99")

    # Exact block ledger: S strict hops, at most S+1 frozen blocks, and at
    # most T=3 frozen hops per block below the strict E^4(99) ceiling.
    block_checks = 0
    for m0 in range(1, args.m0_max + 1, 2):
        strict_max = (m0 - 1) // 2
        for strict_count in range(strict_max + 1):
            maximal_length = strict_count + 3 * (strict_count + 1)
            if maximal_length > 2 * m0 + 1:
                failures.append(
                    f"run ledger failed at m0={m0}, strict={strict_count}"
                )
            block_checks += 1

    # The strict physical ceiling is sharp for the proof ingredients.  At
    # equality D_max=E^4(99), an abstract four-frozen-hop ledger satisfies
    # every source constraint with equality but has N=4 > 2*m0+1=3.
    sharp_depths = [e_values[3], e_values[2], e_values[1], e_values[0], 99]
    sharp_constraints = all(
        sharp_depths[i] >= exact_E_newton(sharp_depths[i + 1])
        for i in range(4)
    )
    sharp_in_scope = (
        sharp_depths[0] <= e_values[3]
        if args.mutate == "weaken_ceiling"
        else sharp_depths[0] < e_values[3]
    )
    if not sharp_constraints:
        failures.append("sharp ceiling ledger failed its source constraints")
    if sharp_in_scope and 4 > 2 * 1 + 1:
        failures.append(
            "physical corollary fails if '< E^4(99)' is weakened to '<=': "
            f"m0=1, depths={sharp_depths}, N=4, bound=3"
        )

    boundary_checked, boundary_strict, boundary_frozen = check_boundary_family(
        failures, args.mutate, args.boundary_hops
    )

    print("L598 DISJOINT EXACT-INTEGER CONTROL")
    print(
        "domain "
        f"m<= {args.m_max}, g<= {args.g_max}, d<= {args.d_max}; "
        f"landing-depth exhaustive cap d'<={dp_max}"
    )
    print(f"frozen_solutions={solutions}")
    print(f"E_iterates_from_99={e_values}")
    print(
        "crossover_certificate "
        f"D98_fails={crossover_98} D99_holds={crossover_99} "
        f"ratio_persists={persistence}"
    )
    print(
        f"block_ledgers_checked={block_checks} "
        f"m0_odd_up_to={args.m0_max} physical_T=3"
    )
    print(
        "strict_ceiling_sharp_input "
        f"m0=1 depths={sharp_depths} N=4 bound=3 "
        f"in_scope={sharp_in_scope}"
    )
    print(
        "boundary_family "
        f"hops_checked={boundary_checked} strict={boundary_strict} "
        f"frozen={boundary_frozen}; N=50,100,500 offsets=1,3,5"
    )
    print(f"mutation={args.mutate or 'none'}")
    for failure in failures[:20]:
        print(f"FAIL {failure}")
    print(f"failure_count={len(failures)}")
    print("L598 DISJOINT RESULT " + ("GREEN" if not failures else "RED"))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
