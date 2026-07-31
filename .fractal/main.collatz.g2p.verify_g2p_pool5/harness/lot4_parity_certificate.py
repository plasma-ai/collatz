#!/usr/bin/env python3
"""Backward-endpoint attack on frozen section (E-prime), exact arithmetic.

The frozen drivers form carries forward and use a built-in modular inverse.
This checker enumerates gap-one depth words terminal-first, forms each carry by
the closed telescope, obtains ``b_N`` by repeated exact modular halving, and
then generates candidate realizations *backwards* from endpoint lifts
``m_N=b_N+kP_N``.

All arithmetic is Python arbitrary-precision integer or ``Fraction`` arithmetic.
There are no floating-point operations or third-party dependencies.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product


def closed_state(depths: tuple[int, ...], n: int) -> tuple[int, int, int]:
    """Return (D_N,H_N,C_N) without using the forward carry recurrence."""
    assert 1 <= n < len(depths)
    d_prefix = [0]
    h_prefix = [0]
    for k in range(n):
        d_prefix.append(sum(depths[: k + 1]))
        h_prefix.append((k + 1) + sum(depths[1 : k + 2]))
    d_n, h_n = d_prefix[n], h_prefix[n]
    c_n = sum(
        (1 << h_prefix[k]) * 3 ** (d_n - d_prefix[k + 1])
        for k in range(n)
    )
    return d_n, h_n, c_n


def repeated_modular_halving(c: int, p: int, count: int) -> int:
    """Return [c*2**(-count)]_p via least-residue halving, no inverse call."""
    assert p >= 3 and p % 2 == 1 and 0 <= c
    state = c % p
    for _ in range(count):
        state = state // 2 if state % 2 == 0 else (state + p) // 2
        assert 0 <= state < p
    return state


def terminal_first_words(hops: int):
    for reversed_depths in product((1, 2), repeat=hops + 1):
        yield tuple(reversed(reversed_depths))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--hops", type=int, required=True)
    parser.add_argument("--endpoint-lifts", type=int, required=True)
    args = parser.parse_args()
    assert 2 <= args.hops <= 16
    assert 2 <= args.endpoint_lifts <= 12

    words = states = endpoint_candidates = even_states = 0
    certificate_checks = 0
    odd_trigger_mutation_fires = stronger_bound_mutation_fires = 0
    first_even_certificate: tuple[int, ...] | None = None
    first_odd_counterexample: tuple[int, ...] | None = None
    first_stronger_counterexample: tuple[int, ...] | None = None

    for depths in terminal_first_words(args.hops):
        for n in range(1, args.hops + 1):
            d, h, c = closed_state(depths, n)
            p, q = 3**d, 1 << h
            b = repeated_modular_halving(c, p, h)
            assert (q * b - c) % p == 0
            s = Fraction(c, p)
            states += 1

            if b % 2 == 0:
                even_states += 1

            # Generate possible terminal mantissas backwards from the coset.
            # For every k, m_N=b+kP and m_0=(Q*m_N-C)/P exactly.  If b is
            # even and m_N is odd, then k is odd, hence m_N>=P and the claimed
            # certificate follows without an orbit simulation.
            for k in range(args.endpoint_lifts):
                m_n = b + k * p
                seed_numerator = q * m_n - c
                assert seed_numerator % p == 0
                m_0 = seed_numerator // p
                if m_0 <= 0 or m_n % 2 == 0:
                    continue
                assert m_0 % 2 == 1

                # Confirm from closed prefix states that this is a genuine
                # finite realization of every requested hop, rather than only
                # a solution of the terminal congruence.
                for prefix in range(1, n + 1):
                    dp, hp, cp = closed_state(depths, prefix)
                    endpoint, remainder = divmod(3**dp * m_0 + cp, 1 << hp)
                    assert remainder == 0 and endpoint > 0 and endpoint % 2 == 1
                assert endpoint == m_n
                endpoint_candidates += 1
                exact_height = Fraction(q * m_n, p)
                assert Fraction(m_0) + s == exact_height

                if b % 2 == 0:
                    assert k % 2 == 1 and k >= 1 and m_n >= p
                    assert Fraction(m_0) + s >= q
                    certificate_checks += 1
                    if first_even_certificate is None:
                        first_even_certificate = (
                            n,
                            d,
                            h,
                            c,
                            p,
                            q,
                            b,
                            k,
                            m_n,
                            m_0,
                        )

                    # Mutation: replacing 2^H by 2^(H+1) is too strong.
                    if Fraction(m_0) + s < 2 * q:
                        stronger_bound_mutation_fires += 1
                        if first_stronger_counterexample is None:
                            first_stronger_counterexample = (
                                n,
                                d,
                                h,
                                c,
                                p,
                                q,
                                b,
                                k,
                                m_n,
                                m_0,
                            )
                elif k == 0 and Fraction(m_0) + s < q:
                    # Mutation: odd b cannot replace even b.  This is an
                    # actual below-onset odd mantissa and violates the claimed
                    # certificate if the parity trigger is flipped.
                    odd_trigger_mutation_fires += 1
                    if first_odd_counterexample is None:
                        first_odd_counterexample = (
                            n,
                            d,
                            h,
                            c,
                            p,
                            q,
                            b,
                            k,
                            m_n,
                            m_0,
                        )
        words += 1

    assert first_even_certificate is not None
    assert first_odd_counterexample is not None
    assert first_stronger_counterexample is not None
    assert certificate_checks > 0
    assert odd_trigger_mutation_fires > 0
    assert stronger_bound_mutation_fires > 0

    # Closed-form controls from opposite sides of the criterion.
    for n in range(1, args.hops + 1):
        # The positive realization m_0=m_N=1 for d=g=1 has b_N=1, odd.
        depths = (1,) * (args.hops + 1)
        d, h, c = closed_state(depths, n)
        p, q = 3**d, 1 << h
        assert c == q - p
        assert repeated_modular_halving(c, p, h) == 1
        assert Fraction(1) + Fraction(c, p) < q

        # The d=2,g=1 negative-seed control has b_N=P_N-1, even.
        depths = (2,) * (args.hops + 1)
        d, h, c = closed_state(depths, n)
        p = 3**d
        assert repeated_modular_halving(c, p, h) == p - 1

    print(
        "LOT4 PASS backward-endpoint parity certificate:",
        f"{words} terminal-first words, {states} states,",
        f"{endpoint_candidates} positive odd endpoint lifts,",
        f"{certificate_checks} even-b certificates",
    )
    print(
        "LOT4 MUTATIONS FIRED:",
        f"odd-trigger={odd_trigger_mutation_fires},",
        f"2^(H+1)-bound={stronger_bound_mutation_fires}",
    )
    print(
        "LOT4 FIRST EVEN CERTIFICATE",
        "(n,D,H,C,P,Q,b,k,mN,m0)=",
        first_even_certificate,
    )
    print(
        "LOT4 FAILING INPUTS:",
        "odd-trigger=",
        first_odd_counterexample,
        "; strengthened-bound=",
        first_stronger_counterexample,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
