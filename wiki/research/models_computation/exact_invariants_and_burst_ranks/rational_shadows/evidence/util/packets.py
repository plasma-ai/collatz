"""Exact finite certificates for the literal unpaid-packet construction.

Called by the owning evidence/main.py through run_checks(checker).
It also runs directly from the repository root in the project environment.

Checks twelve root lifts, two materialized positive sources, and twelve
prefix-localized installations using exact integer arithmetic. Large
exponents are evaluated modulo the stated powers; no large orbit census
is performed. The universal claims require the accompanying proofs.
All inputs are embedded. There are no output files or cached premises.
"""

import json

from tools import Checker, evidence_parser


def run_checks(checker):
    """Run the complete packet panel using the caller's shared Checker."""
    count = 0

    def require(condition, label):
        nonlocal count
        count += 1
        if not checker.check(f'packet: {label}', bool(condition)):
            raise ArithmeticError(f'packet certificate failed: {label}')

    def valuation2(n):
        require(n > 0, 'valuation input is a positive integer')
        return (n & -n).bit_length() - 1

    def affine(word):
        odd, length, carry = 0, 0, 0
        for h in word:
            require(h >= 3, 'return parameter is in the stated alphabet')
            carry = 3 ** (h + 2) * carry + (13 * 3**h - 2 ** (h + 3)) * 2**length
            odd += h + 2
            length += h + 4
        return odd, length, carry

    def residue(word):
        odd, length, carry = affine(word)
        modulus = 2 ** (length + 3)
        r = ((3 * 2**length - carry) * pow(3**odd, -1, modulus)) % modulus
        require(r % 8 == 3, 'literal cylinder has source layer two')
        return r, length

    def lift(generator, target, bits):
        modulus = 2 ** (bits + 4)
        require(generator % 32 == 17, 'binary generator has exact depth four')
        require(target % 16 == 1, 'target belongs to the generated subgroup')
        ell, value, power = 0, 1, generator % modulus
        for j in range(bits):
            require(
                (value - target) % 2 ** (j + 4) == 0,
                'binary lift preserves the previous congruence',
            )
            if (value - target) % 2 ** (j + 5):
                ell += 2**j
                value = value * power % modulus
            power = power * power % modulus
            require(
                (value - target) % 2 ** (j + 5) == 0,
                'binary lift satisfies the next congruence',
            )
        require(0 <= ell < 2**bits, 'lift has the claimed least-exponent bound')
        require(
            pow(generator, ell, modulus) == target % modulus,
            'modular exponentiation independently checks the lift',
        )
        return ell

    def block(n, h):
        start = n
        for parity in (1, 1, 0):
            require(n % 2 == parity, 'materialized source follows OOE')
            n = (3 * n + 1) // 2 if parity else n // 2
            require(n > start, 'OOE segment stays above the source')
        require(valuation2(n + 1) == h, 'compressed odd run has exactly h steps')
        # This formula verifies every odd parity in the long initial run.
        n = 3**h * ((n + 1) // 2**h) - 1
        require(n % 2 == 0, 'compressed odd run ends at an even integer')
        n //= 2
        require(n > start and n % 8 == 3, 'return expands and ends in layer two')
        return n

    roots = []
    for k in range(1, 13):
        tail = (3,) * k
        r, length = residue(tail)
        modulus = 2 ** (length + 4)
        target = (2 * r + 1) * pow(85 * 27, -1, modulus) % modulus
        ell = lift(pow(3, 36, modulus), target, length)
        h = 3 + 36 * ell
        require(
            (9775 * pow(3, h, modulus) + 459) % modulus == 0,
            'all-3 tail satisfies the exact center congruence',
        )
        require(
            (680 * pow(2, h, 27) - 13) % 27 == 0,
            'root source is an integer divisible by three',
        )
        row = {'tail': list(tail), 'ell': str(ell), 'h': str(h)}
        if k <= 2:
            source = (680 * 2**h - 13) // 9
            require(
                0 < source < 2 ** (h + 7), 'root source is the least binary residue'
            )
            require(
                source % 3 == 0 and source % 8 == 3,
                'root source passes the initial unit and layer conditions',
            )
            n = block(source, h)
            require(
                n == (85 * 3**h - 1) // 2, 'materialized endpoint matches its formula'
            )
            for _ in range(k):
                n = block(n, 3)
            row['materialized_source_bits'] = source.bit_length()
        if k <= 3:
            expected = (11, 18, 26)[k - 1]
            require(
                (9775 * pow(3, h, 2 ** (expected + 1)) + 459) % 2 ** (expected + 1)
                == 2**expected,
                'distinguished all-3 certificate has the stated exact valuation',
            )
            row['exact_valuation'] = expected
        roots.append(row)

    localized = []
    for prefix in ((), (3,), (3, 4), (4, 3, 3)):
        odd, length, carry = affine(prefix)
        denominator = 3 ** (odd + 2)
        offset = 13 * 2**length + 9 * carry
        h0 = 3
        while 2 ** (length + h0 + 3) <= offset:
            h0 += 1
        scale = 2 ** (length + h0 + 3)
        jmod = offset * pow(scale, -1, denominator) % denominator
        desired16 = 7 * pow(pow(3, h0, 16), -1, 16) % 16
        j0 = jmod + denominator * ((desired16 - jmod) * pow(denominator, -1, 16) % 16)
        n0 = (j0 * scale - offset) // denominator
        require(0 < n0 < 16 * scale, 'localized base is the least binary source')
        j = j0 + 16 * denominator if n0 % 3 == 2 else j0
        base_source = (j * scale - offset) // denominator
        require(base_source % 3 != 2, 'localized source passes its unit condition')
        period = 4 * denominator
        require(
            pow(2, period, 3 * denominator) == 1,
            'parameter shift preserves integrality and the initial ternary class',
        )
        require(
            pow(3, period, 32) == 17, 'localized binary generator has exact depth four'
        )
        for tail in ((3,), (3, 3), (3, 4, 3)):
            r, tail_length = residue(tail)
            modulus = 2 ** (tail_length + 4)
            target = ((2 * r + 1) * pow(j * pow(3, h0, modulus), -1, modulus)) % modulus
            ell = lift(pow(3, period, modulus), target, tail_length)
            h = h0 + period * ell
            require(
                (j * pow(3, h, modulus) - (2 * r + 1)) % modulus == 0,
                'localized endpoint belongs to the prescribed literal tail',
            )
            require(
                (j * pow(2, length + h + 3, denominator) - offset) % denominator == 0,
                'localized compressed source is an ordinary integer',
            )
            original_class = (
                (j * pow(2, length + h + 3, 3 * denominator) - offset)
                % (3 * denominator)
            ) // denominator
            require(
                original_class == base_source % 3,
                'localized compressed source retains the selected ternary class',
            )
            localized.append(
                {
                    'prefix': list(prefix),
                    'tail': list(tail),
                    'h0': h0,
                    'period': period,
                    'J': j,
                    'ell': str(ell),
                    'h': str(h),
                }
            )

    require(len(roots) == 12, 'the declared twelve root certificates were checked')
    require(
        len(localized) == 12, 'the declared twelve localized certificates were checked'
    )
    return {
        'checks': count,
        'root_certificates': roots,
        'localized_certificates': localized,
        'scope': 'finite positive sources; no fixed-source infinite orbit inferred',
    }


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    result = run_checks(checker)
    print(
        json.dumps(
            {
                'checks': result['checks'],
                'root_cases': len(result['root_certificates']),
                'localized_cases': len(result['localized_certificates']),
                'first_three': result['root_certificates'][:3],
            },
            indent=2,
        )
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
