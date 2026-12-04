#!/usr/bin/env python3
"""Exact finite evidence for GE binary source forms.

Run from the repository root with uv run --no-sync python <this path>.
Inputs: assets/fixtures.json, assets/sign_selection.json and
assets/source_pencil.json and assets/hankel_skew.json.
Dependencies: the repository tools package and
python-flint from its locked environment. Arithmetic: integers and Fractions;
no floating point enters a check. Large discovery searches are not rerun;
small-word kernels are reduced afresh. The stated periodic last minima are
checked, but no general form optimality or infinite survivor exclusion is
certified. Default is the complete finite check.
"""

from __future__ import annotations

import itertools
import json
import math
from collections.abc import Sequence
from fractions import Fraction as F
from pathlib import Path
from typing import Any

from flint import fmpz_mat
from util import hankel_skew, sign_selection, source_pencil

from tools import Checker, evidence_parser

P, Q, R = 243, 128, 115
RHO = F(P, Q)
HERE = Path(__file__).resolve().parent
CHECK = Checker(quiet=True)
Fixtures = dict[str, tuple[list[int], list[int]]]


def require(name: str, condition: bool) -> None:
    """Record checks explicitly; failures also stop unsafe dependent arithmetic."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def v2(value: int | F) -> int:
    """Return the exact binary valuation of a nonzero rational."""
    require('valuation has a nonzero argument', value != 0)
    value = F(value)
    num, den = abs(value.numerator), value.denominator
    return (num & -num).bit_length() - (den & -den).bit_length()


def word_bits(word: str) -> list[int]:
    """Validate and decode a retained literal binary word."""
    require('literal binary input', bool(word) and all(x in '01' for x in word))
    return [int(x) for x in word]


def orbit(
    source: int, word: Sequence[int], p: int = P, sign: int = 1, coset: int = 106
) -> list[int]:
    """Replay integral transitions from the unchanged positive source."""
    r = p - Q
    require('positive ordinary input', type(source) is int and source > 0)
    require('input in stated coset', source % r == coset)
    states = [source]
    for e in word:
        numerator = p * states[-1] + sign * r * e
        require('integral literal transition', e in (0, 1) and numerator % Q == 0)
        states.append(numerator // Q)
    require('preserved source coset', all(y % r == coset for y in states))
    return states


def realizer(word: Sequence[int]) -> int:
    """Find the least positive coset-106 realizer of a finite word."""
    length = len(word)
    mod = Q**length
    a = sum(e * P ** (length - 1 - j) * Q**j for j, e in enumerate(word))
    residue = -R * a * pow(P, -length, mod) % mod
    return residue + mod * ((106 - residue) * pow(mod, -1, R) % R)


def evaluate(c: Sequence[int]) -> F:
    """Evaluate an integer polynomial exactly at 243/128."""
    value = F(0)
    for x in reversed(c):
        value = value * RHO + x
    return value


def masses(c: Sequence[int]) -> tuple[int, int]:
    """Return total coefficient norm and larger signed mass."""
    positive = sum(max(x, 0) for x in c)
    negative = sum(max(-x, 0) for x in c)
    return positive + negative, max(positive, negative)


def unit_evaluation(d: int) -> list[int]:
    """Construct the balanced polynomial with evaluation numerator one."""
    remain = 1
    c = []
    for i in range(d):
        qi = Q ** (d - i)
        x = remain * pow(qi, -1, P) % P
        if x > P // 2:
            x -= P
        c.append(x)
        require('balanced construction divides exactly', (remain - x * qi) % P == 0)
        remain = (remain - x * qi) // P
    return [*c, remain]


def quotient(word: Sequence[int], d: int, s: int) -> dict[str, Any]:
    """Check the saturated integer image and compute escape invariants."""
    a = fmpz_mat([[word[i + j] for i in range(d + 1)] for j in range(s)])
    h, transform = a.transpose().hnf(transform=True)
    require('exact Hermite transformation', h == transform * a.transpose())
    require('unimodular Hermite transformation', abs(int(transform.det())) == 1)
    rows = [
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in range(h.nrows())
        if all(h[i, j] == 0 for j in range(h.ncols()))
    ]
    kernel = fmpz_mat(rows)
    require('saturated kernel rank', kernel.nrows() == d + 1 - a.rank())
    numerator = []
    b = 0
    for i in range(d + 1):
        numerator.append([P**i * Q ** (d - i), b * Q ** (d - i)])
        if i < d:
            b = P * b + word[i] * Q**i
    image_hnf = (kernel * fmpz_mat(numerator)).hnf()
    image = [
        [int(image_hnf[i, j]) for j in range(2)]
        for i in range(image_hnf.nrows())
        if any(image_hnf[i, j] != 0 for j in range(2))
    ]
    hankel = fmpz_mat([[word[i + j] for i in range(d)] for j in range(s + 1)])
    snf = hankel.snf()
    smith = [int(snf[i, i]) for i in range(min(snf.nrows(), snf.ncols()))]
    onto = len(smith) == s + 1 and all(x == 1 for x in smith)
    modulus = Q ** (d + s)
    source = realizer(word[: d + s])
    require(
        'image has the source congruence',
        all((aa * source + R * bb) % modulus == 0 for aa, bb in image),
    )
    if onto:
        require('onto image has rank two', len(image) == 2)
        det = abs(image[0][0] * image[1][1] - image[1][0] * image[0][1])
        require('onto image has exact index', det == modulus)
        require('onto residual rank', a.rank() == s)
        require('coset escape index', math.gcd(R, *(sum(row) for row in rows)) == 1)
    residuals = [sum(row[i] * word[s + i] for i in range(d + 1)) for row in rows]
    return {
        'smith': smith,
        'hankel_onto': onto,
        'image_rank': len(image),
        'escape_index': Q // math.gcd(Q, *residuals),
    }


def check_forms(data: dict[str, Any], fixtures: Fixtures) -> None:
    """Replay all selected rows with their finite nonvanishing and full price."""
    require('retained form coverage', len(data['forms']) == 25)
    for row in data['forms']:
        word, ys = fixtures[row['fixture']]
        c, n, s = row['coefficients'], row['n'], row['s']
        d = len(c) - 1
        require(
            'nonzero integral coefficient vector',
            any(c) and all(type(x) is int for x in c),
        )
        require('form horizon within fixed source', n + d + s <= len(word))
        residuals = [
            sum(ci * word[n + j + i] for i, ci in enumerate(c)) for j in range(s)
        ]
        require('literal zero residuals', not any(residuals))
        value = sum(ci * ys[n + i] for i, ci in enumerate(c))
        ev = evaluate(c)
        norm, height = masses(c)
        cn = F(ys[-1]) / RHO ** len(word)
        require('binary content', value % Q**s == 0)
        require('complete finite real estimate', abs(value - cn * RHO**n * ev) < height)
        require('retained nonzero form', value != 0)
        require('nonzero rational evaluation', ev != 0)
        multiplier = 1
        if row['certificate'] == 'residual':
            require('next residual is in the word', n + d + s < len(word))
            nxt = sum(ci * word[n + s + i] for i, ci in enumerate(c))
            require(
                'retained next residual', nxt == row['next_residual'] and nxt % Q != 0
            )
            require('finite nonvanishing valuation', v2(value) == 7 * s + v2(nxt))
        elif row['certificate'] == 'coset':
            require('source coset escape', sum(c) % R != 0)
            residue = 106 * sum(c) * pow(Q, -s, R) % R
            multiplier = min(residue, R - residue)
            require('mixed congruence lower bound', abs(value) >= multiplier * Q**s)
        else:
            require(
                'balanced rigidity hypothesis',
                row['certificate'] == 'rigidity' and height < Q,
            )
        if 'evaluation_numerator' in row:
            require(
                'retained exact evaluation',
                ev
                == F(
                    int(row['evaluation_numerator']), int(row['evaluation_denominator'])
                ),
            )
        if 'form_value' in row:
            require('retained form value', value == int(row['form_value']))
        if 'multiplier' in row:
            require('retained congruence multiplier', multiplier == row['multiplier'])
        if row['price'] != 'mixed':
            multiplier = 1
        price = norm if row['price'] == 'norm' else height
        require('positive priced threshold', multiplier * Q**s > price)
        threshold = F(multiplier * Q**s - price) / abs(ev) / RHO**n
        require('unchanged source pays its full threshold', threshold < cn)
        require(
            'rational horizon ceiling', threshold < multiplier * Q ** (d + s) / RHO**n
        )


def check_corrections(data: dict[str, Any], fixtures: Fixtures) -> None:
    """Verify exact integral corrections and their unavoidable lower costs."""
    word, ys = fixtures['matched']
    require(
        'correction coverage',
        [(r['d'], r['s']) for r in data['corrections']]
        == [(13, 4), (12, 5), (11, 6), (10, 7)],
    )
    for row in data['corrections']:
        d, s = row['d'], row['s']
        base = unit_evaluation(d)
        ybase = sum(base[i] * ys[i] for i in range(d + 1))
        require('retained base form', ybase == int(row['base_value']))
        c, correction = row['coefficients'], row['correction_coefficients']
        made = base[:]
        for i, x in enumerate(correction):
            made[i] -= P * x
            made[i + 1] += Q * x
        require('exact corrected coefficient vector', c == made)
        require('unit corrected evaluation', evaluate(c) == F(1, Q**d))
        require(
            'corrected literal fit',
            all(sum(c[i] * word[j + i] for i in range(d + 1)) == 0 for j in range(s)),
        )
        z0 = sum(correction[i] * word[i] for i in range(d))
        require('retained forced carry', z0 == int(row['forced_carry_start']))
        value = sum(c[i] * ys[i] for i in range(d + 1))
        require(
            'retained corrected form value',
            value == int(row['form_value']) == Q**s * row['quotient'],
        )
        residue = ys[0] * pow(Q, -(d + s), R) % R
        require(
            'minimal absolute coset quotient',
            abs(row['quotient']) == min(residue, R - residue),
        )
        norm = sum(abs(x) for x in correction)
        require('necessary correction lower bound', R * norm >= Q**s - abs(ybase))
        require('retained correction norm', norm == int(row['correction_norm']))
        require(
            'retained coefficient mass', masses(c)[1] == int(row['coefficient_height'])
        )
        require('correction onto hypothesis', quotient(word, d, s)['hankel_onto'])
    first = data['corrections'][0]
    lower = F(Q**4 - abs(int(first['base_value'])), R)
    require(
        'linear correction bound explicitly false',
        lower == F(250322454, 115) and lower > 2193,
    )


def check_minors(data: dict[str, Any], fixtures: Fixtures) -> None:
    """Recompute retained cofactors and their exact determinant bounds."""
    word, ys = fixtures['minors']
    require(
        'cofactor coverage', [r['s'] for r in data['minors']] == [4, 8, 16, 32, 64, 96]
    )
    for row in data['minors']:
        s = row['s']
        mat = fmpz_mat(
            [[word[i + j] for i in range(s + 1)] for j in range(s)] + [[1] * (s + 1)]
        )
        det = int(mat.det())
        c = []
        for i in range(s + 1):
            sub = fmpz_mat(
                [[int(mat[j, k]) for k in range(s + 1) if k != i] for j in range(s)]
            )
            c.append((-1) ** (s + i) * int(sub.det()))
        require('retained exact cofactors', c == row['coefficients'])
        require(
            'cofactor sum and determinant', sum(c) == det == int(row['determinant'])
        )
        require(
            'cofactor zero residuals',
            all(sum(c[i] * word[j + i] for i in range(s + 1)) == 0 for j in range(s)),
        )
        require(
            'squared Hadamard bounds',
            all(x * x * 2 ** (2 * s) <= (s + 1) ** (s + 1) for x in c),
        )
        require('retained minor escape', bool(det % R) == row['coset_escape'])
        if det % R:
            value = sum(c[i] * ys[i] for i in range(s + 1))
            require('cofactor nonzero content', value != 0 and value % Q**s == 0)
            ev = evaluate(c)
            height = masses(c)[1]
            require('retained minor height', height == int(row['coefficient_height']))
            require(
                'complete cofactor source price',
                F(Q**s - height) / abs(ev) < F(ys[-1]) / RHO ** len(word),
            )


def check_controls(data: dict[str, Any]) -> None:
    """Preserve rational and integer controls and replay explicit failed claims."""
    for item in data['controls']['finite_controls']:
        ys = orbit(
            int(item['source']), item['word'], item['p'], item['sign'], item['coset']
        )
        r = item['p'] - Q
        for c in ([1], [-3, 2, 1], [2, -1, 3], [-item['p'], Q]):
            value = sum(x * ys[i] for i, x in enumerate(c))
            require(
                'control source congruence', value % r == item['coset'] * sum(c) % r
            )
            if sum(c) % r:
                require('control coset nonvanishing', value != 0)
    controls = data['controls']
    rational = F(
        int(controls['periodic_source_numerator']),
        int(controls['periodic_source_denominator']),
    )
    require(
        'periodic rational source in commissioned coset',
        -1 < rational < 0
        and rational.numerator * pow(rational.denominator, -1, R) % R == 106,
    )
    current = rational
    for e in controls['periodic_word']:
        current = (P * current + R * e) / Q
    require('same-coset rational control closes', current == rational)
    for y, e in ((0, 0), (-1, 1)):
        require('constant integer control is fixed', Q * y == P * y + R * e)
        require('constant fitting form vanishes', -y + y == 0 and -e + e == 0)
    ys = orbit(173654016, [0, 0, 1])
    require(
        'nonzero next residual alone is insufficient',
        -P * ys[0] + Q * ys[1] == 0 and -P * 0 + Q * 1 == Q,
    )
    ys = orbit(1114111, [1, 1])
    require('unit-correction counterexample states', ys == [1114111, 2115071, 4015331])
    require('constant-one linear unit numerator impossible', P - Q == R and R > 1)
    a = orbit(311296, [0, 0])[1]
    b = orbit(1827456, [0, 1])[1]
    require(
        'past residue does not determine its lift',
        (a, b) == (590976, 3469311)
        and a % P == b % P == 0
        and a // P == 2432
        and b // P == 14277,
    )
    for low, old, new in itertools.product((0, 1), repeat=3):
        require(
            'one-term sign fit needs all three zero',
            (low + Q * new - P * old == 0) == (low == old == new == 0),
        )
    for s in (1, 2, 4, 8):
        for e in (0, 1):
            word = [e] * (s + 2)
            states = orbit(realizer(word), word)
            c = [1] if e == 0 else [-Q, Q]
            value = sum(ci * states[i] for i, ci in enumerate(c))
            require(
                'positive constant cylinder retains source height',
                value > 0 and value % Q**s == 0,
            )
    # Exact sign identity on deterministic nonconstant positive cylinders.
    for length in (8, 16, 32):
        word = [(i * i + i // 3) % 2 for i in range(length)]
        states = orbit(realizer(word), word)
        b = [(i * i + 1) % 4 for i in range(length - 1)]
        for a in (1, 2, R):
            c = [a] + [0] * (length - 1)
            for i, x in enumerate(b):
                c[i] -= P * x
                c[i + 1] += Q * x
            value = sum(ci * states[i] for i, ci in enumerate(c))
            require(
                'positive quotient identity',
                value == a * states[0] + R * sum(x * word[i] for i, x in enumerate(b))
                and value > 0,
            )
            require(
                'positive quotient retains its mass',
                evaluate(c) == a and -sum(c) == R * sum(b) - a,
            )


def check_dictionary_arc_product() -> None:
    """Test literal block guards, forbidden arc words and product valuations."""
    for multiplier, const0, const1, scale, offset, coset in (
        (3, 251, 287, 36, 31, 106),
        (5, 1087, 1187, 100, 29, 880),
    ):
        p = multiplier**5
        for w, constant, e in (('1110110', const0, 0), ('1101110', const1, 1)):
            residues = []
            for u in range(Q):
                source = scale * u + offset
                x = source
                actual = ''
                for _ in w:
                    odd = x % 2
                    actual += str(odd)
                    x = (multiplier * x + 1) // 2 if odd else x // 2
                if actual == w and (x - offset) % scale == 0:
                    residues.append(u)
                    require('literal affine endpoint', Q * x == p * source + constant)
                    require(
                        'literal normalized endpoint',
                        (x - offset) % scale == 0
                        and Q * ((x - offset) // scale) == p * u + coset + e,
                    )
            require('one legal residue per block', len(residues) == 1)
            if multiplier == 3:
                require(
                    'ternary residue dictionary', residues == [18 if e == 0 else 87]
                )
    sigma = F(Q, P)
    for st in (
        '0111',
        '1000',
        '011011',
        '100100',
        '0110101',
        '1001010',
        '01101001',
        '10010110',
    ):
        w = word_bits(st)
        value = (1 - sigma) * sum(
            (w[j] != w[0]) * sigma ** (j - 1) for j in range(1, len(w))
        )
        require('strict smaller-arc forbidden pattern', value > F(4, 5))
    for k in range(1, 8):
        actual = [(j * j + j // 2) % 2 for j in range(k)]
        source = realizer(actual)
        ys = orbit(source, actual)
        dk = (P**k - Q**k) // R
        factors = []
        for w in itertools.product((0, 1), repeat=k):
            aw = sum(e * P ** (k - 1 - j) * Q**j for j, e in enumerate(w))
            factors.append(dk * source + aw)
            mismatch = next((j for j in range(k) if w[j] != actual[j]), None)
            if mismatch is not None:
                require(
                    'product first-difference valuation',
                    v2(factors[-1]) == 7 * mismatch,
                )
        value = math.prod(factors)
        require(
            'exact periodic-product valuation',
            v2(value) == 7 * (2**k - 1) + v2(F(ys[-1] - source, R)),
        )
        require(
            'complete product real bound', 0 < value < (dk * (source + 1)) ** (2**k)
        )
        if k >= 2:
            require('uniform product price fails', dk >= 371 > Q)
    prefix = [1, 0, 1, 1, 0, 0, 1]
    first = sum(e * sigma**j * (1 - sigma**j) for j, e in enumerate(prefix))
    second = sum(e * sigma**j for j, e in enumerate(prefix)) - sum(
        e * sigma ** (2 * j) for j, e in enumerate(prefix)
    )
    require('one-root kernel introduces a second argument', first == second)


def main() -> int:
    """Run the complete declared finite evidence and return its exit status."""
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE / 'assets' / 'fixtures.json').read_text())
    require('input schema version', data['version'] == 1)
    fixtures = {}
    for name, item in data['fixtures'].items():
        w = word_bits(item['word'])
        ys = orbit(int(item['source']), w)
        fixtures[name] = (w, ys)
    check_forms(data, fixtures)
    require('quotient retained coverage', len(data['quotients']) == 11)
    for row in data['quotients']:
        result = quotient(word_bits(row['word']), row['d'], row['s'])
        require(
            'retained exact quotient invariants',
            all(result[k] == row[k] for k in result),
        )
    onto_count = escape_count = 0
    for w in itertools.product((0, 1), repeat=9):
        item = quotient(w, 5, 3)
        onto_count += item['hankel_onto']
        escape_count += item['escape_index'] > 1
    require('complete small quotient domain', (onto_count, escape_count) == (376, 486))
    word, ys = fixtures['unit']
    require(
        'unit degree coverage',
        [r['d'] for r in data['units']] == [1, 2, 8, 32, 64, 126, 256],
    )
    for row in data['units']:
        d = row['d']
        c = unit_evaluation(d)
        require('retained unit construction', c == row['coefficients'])
        require(
            'unit evaluation and coefficient bound',
            evaluate(c) == F(1, Q**d)
            and all(abs(x) <= 121 for x in c[:-1])
            and abs(c[-1]) <= 136,
        )
        value = sum(c[i] * ys[i] for i in range(d + 1))
        require(
            'unit form source certificate', sum(c) % R == pow(Q, -d, R) and value != 0
        )
        require(
            'unit form lacks free precision',
            v2(value) == row['valuation']
            and sum(c[i] * word[i] for i in range(d + 1)) == row['first_residual'],
        )
    check_corrections(data, fixtures)
    check_minors(data, fixtures)
    check_controls(data)
    check_dictionary_arc_product()
    require('sign selection finite certificates', sign_selection.run() == 0)
    require(
        'source pencil and short-form finite certificates', source_pencil.run() == 0
    )
    require('Hankel skew and separated sign certificates', hankel_skew.run() == 0)
    print('Checked literal blocks, retained finite forms, saturated quotient images,')
    print('all 512 small quotient inputs, unit corrections, cofactors and controls.')
    print('No universal supplier, general form optimality or infinite-orbit exclusion was checked.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
