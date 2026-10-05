#!/usr/bin/env python3
"""Structurally independent exact-arithmetic harness for the L561 row.

Verifier-built refutation harness for the pinned statement of L561
(coset-segment dichotomy) as it stood on 2026-07-27.
Standard library only; exact Python integers throughout; no RNG; no Python
``assert`` statements; exits nonzero on the first falsifying input.

Structural disjointness from the author's evidence leg (evidence/main.py):

* units are CONSTRUCTED as 3i+1 and 3i+2 (author filters ``range`` by
  ``u % 3``);
* the order of 8 is DISCOVERED by a first-return orbit walk (author asserts
  a fixed-length walk plus ``pow`` certificates at maximal proper divisors);
* the coset is built inverse-free by the membership condition
  ``2x mod 3^n in <8>-orbit-set`` (author multiplies by modular inverses and
  an inverse-free power formula);
* M_n(k) is solved from ``(2*8^k) * M == 1 (mod 3^n)`` by an extended-Euclid
  inverse written here (author uses builtin ``pow(.., -1, ..)``);
* clause (e) runs DYADIC-FIRST: t is computed from egcd on (3^n, 2^e) alone,
  the integer 1 + 3^n t is tested for divisibility by a BITMASK, and M is
  reconstructed by a right shift, then compared with the triadic-route M
  (author derives the carry from M and compares it to a pow-inverse);
* two hand-derived instances are pinned as literals and the code is not
  believed unless it reproduces them.

Domain: --quick runs clauses (a)-(d) exhaustively over every full period for
2 <= n <= 7 and clause (e) exhaustively for 2 <= n <= 5 plus a deterministic
boundary+stride sample for n = 6,7.  Full mode runs (a)-(d) exhaustively for
2 <= n <= 12 and (e) exhaustively for 2 <= n <= 9 plus the boundary+stride
sample for n = 10..12.  Each leg prints whether its grid is exhaustive or
sampled, and its position count.
"""

import sys

# The subject as it stood on this date; its pages are retained under
# ../assets/frozen_subject/.
SUBJECT_DATE = "2026-07-27"

# Hand-derived instances (worked by hand in the verification report):
#   n=2, k=1: M=4,  e=4, t=7   (9^-1 mod 16 is 9; t = -9 mod 16 = 7; 1+9*7=64)
#   n=3, k=1: M=22, e=4, t=13  (16*22 = 352 = 1 + 27*13; 27^-1 mod 16 is 3)
HAND = {(2, 1): (4, 4, 7), (3, 1): (22, 4, 13)}

failures = 0


def check(condition, witness):
    """Record one substantive check; print and exit nonzero on falsification."""

    global failures
    if not condition:
        failures += 1
        print(f"FALSIFIED: {witness}")
        sys.exit(1)


def egcd(a, b):
    """Return (g, x) with a*x == g (mod b), g = gcd(a, b), by extended Euclid."""

    old_r, r = a, b
    old_x, x = 1, 0
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_x, x = x, old_x - q * x
    return old_r, old_x


def inverse(a, modulus):
    """Extended-Euclid modular inverse; refuses nonunits."""

    g, x = egcd(a % modulus, modulus)
    check(g == 1, ("nonunit passed to inverse", a, modulus))
    return x % modulus


def stride_sample(length, head=5, buckets=41):
    """Deterministic boundary+stride index sample: first/last head, then a stride."""

    stride = max(1, length // buckets)
    picked = set(range(head)) | set(range(length - head, length))
    picked |= set(range(0, length, stride))
    return sorted(index for index in picked if 0 <= index < length)


def run(n_group, n_dual_exhaustive, n_dual_sampled):
    m_counts = []
    duality_positions = 0
    minima = []

    for n in n_group:
        modulus = 3**n
        period = 2 * 3 ** (n - 2)
        group_order = 2 * 3 ** (n - 1)

        # Leg A: units constructed, order of 8 discovered by first return.
        units = [3 * i + 1 for i in range(3 ** (n - 1))]
        units += [3 * i + 2 for i in range(3 ** (n - 1))]
        check(len(units) == group_order, ("unit count", n, len(units)))

        orbit = []
        value = 1
        for _ in range(group_order + 1):
            orbit.append(value)
            value = value * 8 % modulus
            if value == 1:
                break
        order_eight = len(orbit)
        check(order_eight == period, ("ord(8) != P_n", n, order_eight, period))
        orbit_set = set(orbit)
        check(len(orbit_set) == period, ("orbit repeat before closure", n))

        # Leg A: cube image equals the discovered <8>, index 3 in U_n.
        cubes = {u * u * u % modulus for u in units}
        check(cubes == orbit_set, ("cube image != <8>", n, len(cubes)))
        check(group_order == 3 * len(cubes), ("cube index != 3", n))

        # Leg B: coset built inverse-free by membership 2x in <8>.
        coset = {x for x in units if 2 * x % modulus in orbit_set}
        check(len(coset) == period, ("coset size", n, len(coset)))
        check(min(coset) == 4, ("coset minimum", n, min(coset)))
        mod_nine = {x % 9 for x in coset}
        check(mod_nine == {4, 5}, ("mod-9 image not exactly {4,5}", n, mod_nine))

        # Leg C: triadic-route values solved by extended Euclid, k-indexed.
        values = [inverse(2 * orbit[k], modulus) for k in range(period)]
        check(set(values) == coset, ("route disagreement values!=coset", n))
        check(min(values) == 4, ("full-period minimum", n, min(values)))
        argmin = [k for k, v in enumerate(values) if v == 4]
        check(argmin == [period - 1], ("argmin not uniquely P_n-1", n, argmin))
        for shift in (1, 7, period - 1):
            window = [values[(shift + j) % period] for j in range(period)]
            wmin = min(window)
            wargs = [j for j, v in enumerate(window) if v == wmin]
            check(wmin == 4, ("shifted-window minimum", n, shift, wmin))
            check(
                len(wargs) == 1 and (shift + wargs[0]) % period == period - 1,
                ("shifted-window argmin", n, shift, wargs),
            )
        m_counts.append(period)
        minima.append(min(values))

        # Leg E: dyadic-first duality on the declared grid.
        if n in n_dual_exhaustive:
            indices, tag = range(period), "exhaustive"
        elif n in n_dual_sampled:
            indices, tag = stride_sample(period), "sampled"
        else:
            indices, tag = (), "skipped"
        for k in indices:
            exponent = 3 * k + 1
            two_power = 1 << exponent
            mask = two_power - 1
            t = (-inverse(modulus, two_power)) % two_power
            check(0 < t < two_power, ("t out of range", n, k, t))
            numerator = 1 + modulus * t
            check(numerator & mask == 0, ("2^e does not divide 1+3^n t", n, k))
            check(
                (modulus * t) & mask != 0,
                ("sign-site: 2^e divides 3^n t (the +1 was droppable)", n, k),
            )
            rebuilt = numerator >> exponent
            check(1 <= rebuilt < modulus, ("rebuilt M out of range", n, k))
            check(rebuilt == values[k], ("duality mismatch", n, k, rebuilt))
            check(rebuilt >= 4, ("pointwise floor at the pinch", n, k, rebuilt))
            if (n, k) in HAND:
                check(
                    (rebuilt, exponent, t) == HAND[n, k],
                    ("hand-derived instance mismatch", n, k, rebuilt, exponent, t),
                )
            duality_positions += 1
        if tag != "skipped":
            print(f"    (e) n={n}: {tag}, {len(tuple(indices))} positions")

    # Leg D: the checked full-period minima are the constant 4.
    check(set(minima) == {4}, ("nonconstant minima", minima))
    check(len(minima) == len(list(n_group)), ("conductor coverage", minima))

    print(f"  (a)-(d) exhaustive full periods, n={n_group[0]}..{n_group[-1]}: ")
    print(f"    {sum(m_counts)} period positions; minima={minima}")
    print(f"  (e) total duality positions: {duality_positions}")


def main():
    quick = "--quick" in sys.argv[1:]
    if quick:
        n_group = range(2, 8)
        n_dual_exhaustive = set(range(2, 6))
        n_dual_sampled = {6, 7}
    else:
        n_group = range(2, 13)
        n_dual_exhaustive = set(range(2, 10))
        n_dual_sampled = {10, 11, 12}
    print(
        f"L561 independent harness (subject of {SUBJECT_DATE}), "
        f"mode={'quick' if quick else 'full'}"
    )
    run(n_group, n_dual_exhaustive, n_dual_sampled)
    check(failures == 0, ("failure counter", failures))
    print("L561 independent harness: PASS (all legs green, 0 falsifications)")
    sys.exit(0)


if __name__ == "__main__":
    main()
