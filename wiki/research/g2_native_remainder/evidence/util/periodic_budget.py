"""Structured counterexample search for the original-height bank.

Periodic rational inputs are only search guides. A reported failure is rebuilt
as one positive ordinary integer and replayed through the required prefix.
"""

from fractions import Fraction as Q
from itertools import product

from .native import MAC, word_data
from .obligations import require


def rational_source(bits):
    w = ''.join((MAC[b] for b in bits))
    E = 0
    for j, e in enumerate(w):
        E = 3 * E if e == '1' else E + 2**j
    return (Q(E, 2 ** len(w) - 3 ** (5 * len(bits))), w)


def search(period, steps):
    tested, exact_lifts = (0, 0)
    for p in range(1, period + 1):
        for bits in product((0, 1), repeat=p):
            src, w = rational_source(bits)
            a, b = (src.numerator, src.denominator)
            current = a
            for _ in range(7):
                current = 3 * current // 2 if current % 2 == 0 else (current + b) // 2
            Rnum = 2 * a - current
            require(
                Q(Rnum, b) == (13 * src - (172 - 36 * bits[0])) / 128,
                'Q(Rnum, b) == (13 * src - (172 - 36 * bits[0])) / 128',
            )
            U_period = [t for t, e in enumerate(w) if e == '0']
            output = Rnum
            zeros = 0
            tested += 1
            for v in range(steps):
                if output % 2:
                    u = (
                        zeros // len(U_period) * len(w)
                        + U_period[zeros % len(U_period)]
                    )
                    L = 7 * ((max(u, v) + 7 + 6) // 7)
                    D = abs(7 * v - 6 * u)
                    safe_exponent = L - 1 - b.bit_length()
                    if 2**L > 2 * abs(a) and 2 * D <= 7 * safe_exponent:
                        zeros += 1
                        output = (output + b) // 2
                        continue
                    r = a * pow(b, -1, 2**L) % 2**L
                    exact_lifts += 1
                    if 2 ** (2 * D) > r**7:
                        blocks = L // 7
                        actual_bits = (bits * ((blocks + p - 1) // p))[:blocks]
                        _, got, _, _ = word_data(r, L)
                        require(
                            got == ''.join((MAC[e] for e in actual_bits)),
                            "got == ''.join((MAC[e] for e in actual_bits))",
                        )
                        R = (13 * r - (172 - 36 * bits[0])) // 128
                        require(2 <= R < r, '2 <= R < r')
                        _, ow, _, _ = word_data(R, L - 7)
                        U = [j for j, e in enumerate(got[: L - 7]) if e == '0']
                        V = [j for j, e in enumerate(ow) if e == '0']
                        require(
                            U[zeros] == u and V[zeros] == v,
                            'U[zeros] == u and V[zeros] == v',
                        )
                        return dict(
                            status='counterexample',
                            period=p,
                            bits=''.join(map(str, bits)),
                            tested=tested,
                            exact_lifts=exact_lifts,
                            source=str(src),
                            source_integer=r,
                            remainder_integer=R,
                            blocks=blocks,
                            event=zeros,
                            source_zero=u,
                            output_zero=v,
                            debt=str(Q(D, 7)),
                            source_bits=r.bit_length(),
                            fixed_slope='6/7',
                            budget='log2(source_integer)/2',
                        )
                    zeros += 1
                    output = (output + b) // 2
                else:
                    output = 3 * output // 2
    return dict(
        status='no_counterexample_in_test',
        max_period=period,
        output_steps=steps,
        tested=tested,
        exact_lifts=exact_lifts,
    )
