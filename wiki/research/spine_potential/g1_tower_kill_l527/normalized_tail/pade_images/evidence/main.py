"""Reconstruct partial-Pade images, verify finite escape witnesses and controls.

The default also reproduces all failed scalar and interpolation height tests
reported by the owner. Quick mode keeps the controls, one base witness,
one late-defect witness and one integral exact sequence. Neither mode proves
cofinal height, shortestness, or an ordinary integer realization of a bank.
"""

import json
import sys
from functools import lru_cache
from pathlib import Path

from flint import fmpq_mat
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from checks import CHECKER, require
import kernel

kernel.make_kernel = lru_cache(maxsize=64)(kernel.make_kernel)

import image

image.structure = lru_cache(maxsize=32)(image.structure)

import controls
import defect
import interpolation
import normality
import pade
import sparse
import vertical


def verify_witness(record, basis, bank):
    """Verify a retained input by exact membership, not equality to LLL output."""
    certificate = record['certificate']
    require(len(certificate) == 4, 'four retained coefficients')
    solution = fmpq_mat(basis).transpose().solve(fmpq_mat([[x] for x in certificate]))
    require(
        all(x.denominator == 1 for x in solution),
        'certificate belongs to the reconstructed unsaturated image',
    )
    a, b, c, d = certificate
    require(a * d - b * c != 0, 'two forms have no common root')
    require(
        (a + b * bank) % (1 << record['V']) == 0,
        'first form has the retained precision at the one bank',
    )
    require(
        (c + d * bank) % (1 << record['V']) == 0,
        'second form has the retained precision at the one bank',
    )
    require(
        sum(abs(x) for x in certificate).bit_length() == record['H'],
        'full four-coordinate norm bit length',
    )


def check_images(quick):
    data = json.loads((HERE / 'assets/witnesses.json').read_text())
    base_cases = data['base'][:1] if quick else data['base']
    defect_cases = data['defects'][-1:] if quick else data['defects']
    for record in base_cases:
        spec = tuple(record[k] for k in ('h', 'n', 'r', 'k'))
        result = image.structure(*spec)
        require(result['V'] == record['V'], 'reconstructed base precision')
        bank = pade.residue(3, 1, 1, record['h'], record['V'] + 256)
        verify_witness(record, result['hnf'], bank)
        print(f'base {spec}: V={record["V"]}, H={record["H"]}', flush=True)
    for record in defect_cases:
        spec = tuple(record[k] for k in ('h', 'n', 'r', 'k'))
        result = defect.run(image.structure(*spec), record['J'])
        require(result['V'] == record['V'], 'reconstructed defect precision')
        bank = defect.defect_residue(record['h'], record['J'], record['V'] + 256)
        verify_witness(record, result['hnf'], bank)
        print(
            f'defect {spec}, J={record["J"]}: V={record["V"]}, H={record["H"]}',
            flush=True,
        )
    for record in data['vertical'][:1] if quick else data['vertical']:
        spec = tuple(record[k] for k in ('h', 'n', 'r', 'k'))
        result = vertical.check(*spec)
        require(
            result['vertical_factor'] == record['vertical_factor'],
            'integral exact-sequence factor',
        )
        print(f'exact sequence {spec}: gamma={result["vertical_factor"]}', flush=True)
    if not quick:
        n30 = image.structure(5, 30, 15, 0)
        expected = [
            1,
            2**63 * 3,
            2**249 * 3**28 * 5**2 * 19,
            2**257 * 3**39 * 5**2 * 19,
        ]
        require(n30['smith'] == expected, 'full n=30 Smith factors')
        n40 = image.structure(5, 40, 20, 0)
        require(
            all(t['content'] == 25 for t in n40['normalization']),
            'n=40 joint coefficient contents',
        )
        for value in n40['smith'][-2:]:
            for prime in (2, 3):
                while value % prime == 0:
                    value //= prime
            require(value == 13 * 19, 'n=40 odd non-multiplier Smith part')


def check_height_tests():
    monic_expected = [
        (10, 2, 147, 149),
        (15, 2, 228, 294),
        (20, 4, 459, 703),
        (30, 5, 830, 1793),
    ]
    dense_expected = [5, -63, -231, -956]
    for (n, k, value, height), dense_margin in zip(
        monic_expected, dense_expected, strict=True
    ):
        records = pade.run(5, n)
        monic = next(
            z['best']
            for z in records
            if z.get('method') == 'monic_kink' and z['l'] == n - 1
        )
        require(
            (monic['k'], monic['V'], monic['H']) == (k, value, height),
            'monic scalar height test',
        )
        require(
            max(z['best']['margin'] for z in records if z.get('method') == 'dense')
            == dense_margin,
            'nonmonic scalar height test',
        )
        print(f'scalar n={n}: monic margin={value - height}', flush=True)
    for n, r, expected in (
        (10, 5, 21),
        (20, 10, 22),
        (20, 15, 21),
        (30, 15, 23),
        (30, 20, 6),
    ):
        result = kernel.run(5, n, r)
        require(
            result['best']['margin'] == expected,
            'freed-coefficient single-row first test',
        )
    for h, r, value, height in (
        (1, 3, 100, 53),
        (3, 3, 201, 188),
        (5, 3, 325, 317),
        (5, 5, 1200, 1317),
        (5, 8, 4345, 5029),
        (5, 10, 8075, 9566),
        (5, 12, 13502, 16251),
    ):
        result = interpolation.run(h, r)
        require(
            (result['V'], result['H']) == (value, height),
            'primitive interpolation height test',
        )
        print(f'interpolation h={h}, r={r}: V={value}, H={height}', flush=True)
    for h, m, ell, k, value, height in (
        (5, 2, 10, 0, 47, 48),
        (5, 4, 20, 0, 115, 125),
        (5, 6, 30, -3, 83, 108),
        (5, 8, 40, -3, 165, 213),
        (5, 10, 50, -4, 216, 297),
        (3, 4, 12, 0, 81, 83),
        (1, 4, 4, 4, 107, 86),
        (5, 4, 30, -2, 115, 125),
        (5, 6, 45, -6, 83, 108),
    ):
        result = sparse.run(h, m, ell)['best']
        require(
            (result['k'], result['V'], result['H']) == (k, value, height),
            'explicit q-product height test',
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    normality.check()
    controls.run()
    check_images(args.quick)
    if args.quick:
        print(
            'QUICK: all controls, one base, one late defect, one exact sequence; '
            'height grids and n=40 arithmetic omitted'
        )
    else:
        check_height_tests()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
