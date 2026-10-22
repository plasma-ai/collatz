"""Finite controls for causal word loops and coordinate path gluing.

Run from repository root with uv run --no-sync python <this path>.
Both modes: prescribed first-pair columns/signs first; all words of
lengths 1..7 with a delay on five 129-bit inputs; seven compatible rung
pairs at both signs through 257 bits. Stdlib plus tools, no files written.
Conductor/order-free constructor is in util/word_loop.py. Exact modular
and rational controls use denominators independently. The proof, not the
samples, establishes arbitrary-word and arbitrary-coordinate semantics.
"""

from __future__ import annotations

import importlib.util
from itertools import product
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser

from util.word_loop import mediant_word, require, word_loop


PATH = (
    Path(__file__).resolve().parents[2]
    / 'L789_reciprocal_carry_strip/evidence/util/strip.py'
)
SPEC = importlib.util.spec_from_file_location('word_loop_controls', PATH)
require(SPEC is not None and SPEC.loader is not None, 'missing declared L789 helper')
STRIP = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(STRIP)
RUNGS = ((5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41), (84, 53), (149, 94))


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    try:
        w0, w1 = mediant_word(8, 5), mediant_word(19, 12)
        for sigma, original, base, expected in (
            (1, 5, 2201, ((1, 1), (1, 0))),
            (-1, 8, 4952, ((0, 0), (0, 1))),
        ):
            correction = word_loop(w0, word_loop(w1, STRIP.integer_bits(sigma, 77)))
            source = STRIP.rational_digits(original, 13, 96)[19:]
            out, carries = STRIP.add_streams(source, correction)
            states = tuple((correction[n], carries[n]) for n in (64, 76))
            require(
                states == expected and states[0] != states[1],
                'first word-loop split failed',
            )
            require(
                out == STRIP.rational_digits(base, 7153, 77), 'first target mismatch'
            )
            checks.check(
                f'prescribed first pair with mediant-word loops, sign {sigma:+d}', True
            )
            print(
                {
                    'sign': sigma,
                    'states_at64_76': states,
                    'word_lengths': (len(w0), len(w1)),
                }
            )
        cases = words = 0
        length, modulus = 129, 1 << 129
        for width in range(1, 8):
            for letters in product('DT', repeat=width):
                word = ''.join(letters)
                if 'D' not in word:
                    continue
                words += 1
                a, k = word.count('D'), word.count('T')
                denominator = 3**k - 2**a
                for value in (-17, -1, 0, 1, 19):
                    bits = STRIP.integer_bits(value, length)
                    out = word_loop(word, bits)
                    x = STRIP.bits_value(out)
                    require(
                        x == value * pow(denominator, -1, modulus) % modulus,
                        'word reciprocal mismatch',
                    )
                    for n in range(1, length + 1):
                        require(
                            (denominator * (x % (1 << n)) - value) % (1 << n) == 0,
                            'prefix congruence failed',
                        )
                    geometric = (
                        sum(
                            (1 << (a * j)) * value * pow(3, -k * (j + 1), modulus)
                            for j in range((length - 1) // a + 1)
                        )
                        % modulus
                    )
                    require(x == geometric, 'finite contraction sum mismatch')
                    cases += 1
        checks.check(
            'all small interleavings, five inputs and every 129-bit prefix',
            words == 247 and cases == 1235,
        )
        rung_cases = 0
        for source, target in zip(RUNGS, RUNGS[1:]):
            e0, e1 = (3**k - 2**a for a, k in (source, target))
            p, q = abs(e0), abs(e1)
            eta = 1 if e0 * e1 > 0 else -1
            u, v = mediant_word(*source), mediant_word(*target)
            require(
                (u.count('D'), u.count('T')) == source
                and (v.count('D'), v.count('T')) == target,
                'path coordinate changed',
            )
            for sigma in (1, -1):
                g = -sigma * pow(q, -1, p) % p
                b = (g * q + sigma) // p
                correction = word_loop(
                    u, word_loop(v, STRIP.integer_bits(-sigma * eta, 257))
                )
                out, _ = STRIP.add_streams(STRIP.rational_digits(g, p, 257), correction)
                require(
                    out == STRIP.rational_digits(b, q, 257),
                    'compatible graph-gluing output',
                )
                rung_cases += 1
        checks.check(
            'seven compatible pairs, both signs, independently generated path words',
            rung_cases == 14,
        )
        for u, v in (('D', 'T'), ('DT', 'DDT'), (w0, w1)):
            a, k, b, l = u.count('D'), u.count('T'), v.count('D'), v.count('T')
            det = a * l - b * k
            require(
                a * (k + l) - (a + b) * k == det and (a + b) * l - b * (k + l) == det,
                'coordinate determinant under gluing',
            )
            if 'D' in u + v:
                x = word_loop(u + v, STRIP.integer_bits(1, 129))
                require(
                    STRIP.bits_value(x)
                    == pow(3 ** (k + l) - 2 ** (a + b), -1, modulus),
                    'concatenated-loop reciprocal',
                )
        checks.check(
            'both fixed gluing operations preserve the coordinate determinant', True
        )
        try:
            word_loop('TT', [1] * 8)
        except ValueError:
            refused = True
        else:
            refused = False
        checks.check('delay-free feedback refused', refused)
        print(
            {'word_count': words, 'input_cases': cases, 'rung_sign_cases': rung_cases}
        )
    except (ValueError, ArithmeticError, TypeError) as error:
        checks.check('complete word-loop instrument', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
