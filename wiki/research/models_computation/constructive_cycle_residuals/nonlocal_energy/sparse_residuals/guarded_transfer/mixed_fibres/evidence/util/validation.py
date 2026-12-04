"""Validate filters and independently evaluate every retained coefficient vector."""

import json
import os

from common import EVIDENCE, ROOT, WORD, require
from chan import gmpy2, mpz
from screen_fast import compose
from compile_sparse import chosen_rotations, compile_word
from fast_channel import fast_visits, test as ternary_tests
from binary_channel import test as binary_reference_tests
from binary_fast import visits as binary_visits, test as binary_tests
from sanity import controls
from two_fibre_mixed import actual_channel


def main():
    print(f'pid {os.getpid()}', flush=True)
    ternary_tests()
    binary_reference_tests()
    binary_tests()
    require('thirty complete native controls', len(controls()) == 30)
    old = (
        ROOT
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
    )
    words = {190537: json.loads(WORD.read_text()), 15601: json.loads(old.read_text())}
    w = words[190537]
    A, P, rho = compose(w)
    D = (mpz(1) << A) - P
    require(
        'original conductor and coprimality',
        D.bit_length() == 301971
        and gmpy2.gcd(D, rho) == 1
        and (P // 3) // D == 5167357,
    )
    require('exponent counts', [w.count(i) for i in (1, 2, 3)] == [93463, 82691, 14383])
    for path in sorted((EVIDENCE / 'assets').glob('*.json')):
        certificate = json.loads(path.read_text())
        if not isinstance(certificate, dict) or 'coefficients' not in certificate:
            continue
        coefficients = {int(i): mpz(c) for i, c in certificate['coefficients'].items()}
        word = words[certificate['K']]
        denominator, numerators = chosen_rotations(word, set(coefficients))
        literal = sum(
            (value * numerators[i] for i, value in coefficients.items()), mpz(0)
        )
        mass = sum(map(abs, coefficients.values()))
        height = max(map(abs, coefficients.values()))
        require(
            f'{path.name}: original denominator and exact dot product',
            denominator == mpz(certificate['original_D'])
            and literal == mpz(certificate['literal_numerator']),
        )
        require(
            f'{path.name}: strict literal band and costs',
            0 < literal < 2 * denominator
            and sum(coefficients.values()) % 2 == 0
            and len(coefficients) == certificate['support']
            and mass.bit_length() == certificate['mass_bits']
            and height.bit_length() == certificate['height_bits'],
        )
    for witness, expected, K in (
        ('larger_horizon.json', 'compiled_source_190537.json', 190537),
        ('binary_fixed15601.json', 'compiled_binary15601.json', 15601),
    ):
        row = json.loads((EVIDENCE / 'assets' / witness).read_text())
        certificate = json.loads((EVIDENCE / 'assets' / expected).read_text())
        denominator, numerator, H, _, _ = actual_channel(
            words[K], row['label'], row['shift']
        )
        raw = (
            mpz(row['t']) * numerator
            + (mpz(row['scale']) - row['shift'] * mpz(row['t'])) * denominator
        )
        normalized, v2 = gmpy2.remove(abs(raw), 2)
        normalized, v3 = gmpy2.remove(normalized, 3)
        require(
            f'{witness}: raw valuations and strict norm',
            (v2, v3) == (row['raw_v2'], row['raw_v3']) and 0 < normalized < denominator,
        )
        finder = fast_visits if K == 190537 else binary_visits
        depths = finder(denominator, H, row['depth'])
        require(
            f'{witness}: first visit on selected channel',
            depths and depths[0] == row['depth'],
        )
        replay = compile_word(words[K], row)
        require(
            f'{witness}: recomputed source-window compiler',
            all(
                replay[key] == certificate[key]
                for key in (
                    'coefficients',
                    'original_D',
                    'literal_numerator',
                    'support',
                    'mass_bits',
                    'height_bits',
                    'backward_length',
                    'forward_length',
                )
            ),
        )


if __name__ == '__main__':
    main()
