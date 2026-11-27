"""Exact smooth prices, structural controls and complete finite ray incidence.

All modes run the full declared domains. Arithmetic decisions use integers
and Fraction. No infinite schedule supplier or absence in an infinite bank
is asserted. Results are written only to ignored evidence/output/.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import literal_inverse
import literal_replacement
import structural_tests
import value_tests


def save(name: str, data: object) -> None:
    """Write reproducible output beneath the evidence owner."""
    out = Path(__file__).resolve().parent / 'output'
    out.mkdir(exist_ok=True)
    (out / (name + '.json')).write_text(json.dumps(data, default=str, indent=2) + '\n')


def prices() -> None:
    """Check complete local prices and native cycle controls."""
    data = value_tests.formula_tests()
    literal_inverse.lit.need(
        sum(z['checked'] for z in data['counts']) == 3997,
        'complete declared formula fixture count',
    )
    literal_inverse.lit.need(
        data['examples'][0]['N'] == F(225491, 524288), 'known full-gcd minimum witness'
    )
    save('prices', data)


def structure() -> None:
    """Check finite density domains and exact tape realizers."""
    data = structural_tests.run()
    literal_inverse.lit.need(
        len(data['density']) == 16, 'all independent density domains'
    )
    literal_inverse.lit.need(
        [z['n'].bit_length() for z in data['tapes']] == [105, 393, 1545],
        'three distinct finite-prefix realizers',
    )
    save('structure', data)


def native() -> None:
    """Check all declared native window combinations."""
    data = value_tests.native_tests()
    literal_inverse.lit.need(
        [len(z['records']) for z in data] == [16, 174, 14],
        'complete bounded-depth full-pd window domain',
    )
    literal_inverse.lit.need(
        [sum(q['pair_half'] for q in z['records']) for z in data] == [15, 174, 14],
        'exact common-cut pair tests',
    )
    save('native', data)


def census() -> None:
    """Check the fixed complete local-row census samples."""
    data = value_tests.corrected_census()
    literal_inverse.lit.need(len(data) == 44, 'fixed census input set')
    z = next(z for z in data if z['n'] == 4194303 and z['t'] == 36)
    literal_inverse.lit.need(
        z['mu'] == 32975 and z['row'] == (16384, -32975),
        'uncapped global smooth-height witness',
    )
    save('census', data)


def incidence() -> None:
    """Check the complete finite literal incidence domains."""
    data = literal_inverse.fixtures()
    control, bridge = data['control'], data['bridge']
    literal_inverse.lit.need(
        control['clearings'] == 15455 and bridge['clearings'] == 179913,
        'all positive conductors and every donor in declared endpoint ranges',
    )
    literal_inverse.lit.need(
        control['first_matches']['known_literal']['descriptor'] == (47, 16, 48, 18, 2),
        'known literal positive-control descriptor',
    )
    matches = bridge['first_matches']
    literal_inverse.lit.need(
        matches['old71'] is None and matches['early104'] is None,
        'complete finite-domain absence of two prescribed originals',
    )
    literal_inverse.lit.need(
        matches['next109']['descriptor'] == (104, 87, 106, 83, 2)
        and bridge['target_rays']['next109'] == bridge['target_rays']['held112'],
        'positive literal witness and later original alias',
    )
    passes = [
        z['t']
        for z in bridge['direct_literal_repair']
        if z['R2_over_X'] <= 1 and z['storage_max'] <= 1
    ]
    literal_inverse.lit.need(
        passes == [84, 85, 86, 88, 89],
        'every full-pd direct switch and all intervening storage letters',
    )
    save('incidence', data)


def replacement() -> None:
    """Check the explicit finite literal replacement and deadline witness."""
    data = literal_replacement.run()
    literal_inverse.lit.need(
        [r['locals'][0]['local'] for r in data['rows']]
        == [(115, 319), (3486784401, -14581653803)],
        'exact incoming and outgoing local representatives at71',
    )
    literal_inverse.lit.need(
        [z['t'] for z in data['passing_switches']]
        == [84, 85, 86, 88, 89, 91, 94, 95, 96, 98, 99, 102, 103, 105, 106, 108, 112],
        'all full-pd direct switches and intervening storage71..112',
    )
    literal_inverse.lit.need(
        next(z for z in data['passing_switches'] if z['t'] == 106)['depth'] == 0,
        'switch106 has full-pd depth zero',
    )
    save('literal_replacement', data)


def main() -> int:
    """Run every declared evidence group and propagate failures."""
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, action in [
        ('full prices and cycles', prices),
        ('structural controls', structure),
        ('native window family', native),
        ('complete census fixtures', census),
        ('complete finite incidence and intrinsic repair', incidence),
        ('literal replacement and stored odd-run original', replacement),
    ]:
        print('Checking ' + label, flush=True)
        try:
            action()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
