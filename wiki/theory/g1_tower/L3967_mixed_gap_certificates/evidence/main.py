"""Reconstruct the mixed-gap certificates and their bounded-defect first tests.

Default: exact certificates at orders 1,2,4,8,12, a complete original prefix,
three boundary parameter choices, slope-six and multiplier-five controls;
complete aggregate-kernel quotient minima at orders 1 through 4 on both the
structured word and its Thue-Morse depth defect, plus failed templates at
orders 8 and 12. Quick mode keeps orders 1,2,4, the prefix, all parameter
boundaries and signed controls, and defect quotient tests through order 2.
All contacts, positive deposits, full coefficient and image gcds, original
charge and independently reconstructed source valuations are checked exactly.
Uses python-flint and retained L3966/L3965 rational-hull/minimum helpers.
No external inputs. Guards survive -O. Finite samples imply no cofinal bound.
"""

# ruff: noqa: E402
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(
    0, str(ROOT / 'wiki/theory/g1_tower/L3966_periodic_source_quotient/evidence/util')
)
sys.path.insert(0, str(HERE / 'util'))
import macro_repair as mr
import macro_theta as mt


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = []
    for n in (1, 2, 4) if args.quick else (1, 2, 4, 8, 12):
        output.append(mt.certificate(n))
        checker.check(
            f'mixed-gap exact contacts, denominator, value and full price n={n}', True
        )
    output.append(mt.certificate(4, prefix=(4, 3, 19)))
    for n, d0, n0 in ((2, 1, 0), (2, 3, 2), (4, 1, 20)):
        output.append(mt.certificate(n, d0=d0, n0=n0))
    checker.check('complete original prefix and boundary family parameters', True)
    for n in (2,) if args.quick else (2, 4, 8):
        output.append(mt.certificate(n, h=6, multiple=3))
    for n in (1,) if args.quick else (1, 2, 4):
        output.append(mt.certificate(n, multiplier=5))
    checker.check(
        'slope-six first test and multiplier-five loss of the positive margin', True
    )
    mt.require(3**72 < 2**115 < 5**72, 'exact sign of the multiplier-sensitive margin')
    mt.require(3**12 > 2**19, 'rational lower bound used in the slope-six budget')
    # Signed transport is tested at the same original source precision.
    row = output[0]
    ds, gs, _ = mt.word(30)
    bits = row['H'] + 80
    plus = mt.pc.qh.source_residue(ds, gs, bits)
    minus = mt.pc.qh.source_residue(ds, gs, bits, eta=-1)
    U, V = map(int, row['pair'])
    mt.require(minus == (-plus) % (1 << bits), 'signed source reflection')
    value = (U * minus - V) % (1 << bits)
    mt.require(
        value and mt.pc.qh.jm.v2q(value) == row['H'], 'signed nonzero form value'
    )
    mt.require(
        mt.pc.qh.source_residue([4, 3] * 50, [1, 3] * 50, 180, eta=-1) == 17,
        'actual signed-seventeen cycle',
    )
    mt.require(
        mt.pc.qh.source_residue([2] * 100, [3] * 100, 180, multiplier=5) == 1,
        'multiplier-five state 3M+1 cycle',
    )
    for M in (1, 7, 9, 17):
        mt.require((mt.Q(9, 4096) * (M - 7) == 0) == (M == 7), 'seed-seven actual root')
    checker.check(
        'signed source and value, actual cycle controls and seed-seven zero', True
    )
    defect = mt.perturbation_test()
    mt.require(
        defect['contact_valuations'] == [1280, 1437, 1575],
        'three explicit failed contacts',
    )
    checker.check(
        'unchanged simultaneous polynomial fails on the bounded depth defect', True
    )
    repairs = []
    for n in (1, 2) if args.quick else (1, 2, 3, 4):
        for perturb, label in (
            (None, 'affine macro'),
            (lambda i: i.bit_count() % 2, 'TM depth defect'),
        ):
            result = mr.run(n, perturb, label)
            forms = result['quotient']['forms']
            pairs = [list(map(int, f['pair'])) for f in forms]
            mt.require(
                mt.pc.qh.det(*pairs) != 0, 'independent primitive repaired forms'
            )
            mt.require(
                all(mt.Q(f['root']) < 0 for f in forms), 'negative repaired roots'
            )
            for form in forms:
                mt.require(
                    mt.Q(form['charge']) < 2 ** form['H'], 'strictly positive paid gain'
                )
            repairs.append(result)
        checker.check(f'complete word-adapted quotient repair, both words n={n}', True)
    if not args.quick:
        for n in (8, 12):
            repairs.append(
                mr.run(
                    n, lambda i: i.bit_count() % 2, 'TM depth defect', quotient=False
                )
            )
        checker.check(
            'larger unchanged templates fail without a claim about other directions',
            True,
        )
    out = HERE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'witnesses.json').write_text(
        json.dumps(
            dict(certificates=output, failed_contacts=defect, repairs=repairs), indent=2
        )
        + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
