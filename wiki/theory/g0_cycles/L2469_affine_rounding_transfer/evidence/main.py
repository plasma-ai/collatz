"""Exact finite evidence for L2469; --quick has the same declared scope.

Rebuild the reciprocal simple-cycle census through odd denominator 10001,
the numerator census through 101, all 293 height-two strip tests, the dyadic
carry certificate, the residue-guard counterexample, and native controls.
No ordinary-source selection theorem or all-walk census is asserted.
"""
from fractions import Fraction
from pathlib import Path
import json
import sys
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checking import CHECK, need
import residue_rounding as reciprocal
import rational_rounding as rational
import layer_rounding as layers


def main():
    evidence_parser(__doc__).parse_args()
    rotation = reciprocal.backward_rotation()
    need(rotation == 3750, 'complete ordinary binary predecessor test')
    first = reciprocal.search(10001)
    need(first['counts'] == dict(cycles=10122, mixed=122, positive_mixed=0),
         'complete reciprocal simple-cycle census')
    print('reciprocal simple cycles through denominator 10001: passed', flush=True)

    second = rational.search(101)
    need(second['counts'] == dict(parameters=2106, cycles=5047, mixed=443,
                                 positive_mixed=379, positive_mixed_unit=188,
                                 sector_unit=0, minimum_33_unit=0),
         'complete numerator simple-cycle census')
    need(second['largest_minimum'] == '319/13', 'largest admitted minimum')
    native_bits = rational.native_controls()
    need(len(native_bits) == 5, 'all native bit controls retained')

    # A closed residual walk need not be the actual residues of an ordinary
    # source when its denominator shares the source conductor.
    source, target, residues, bits = (2, 2), (3, 1), (0, 1), (0, 1)
    ns, delta = reciprocal.numerator(source)
    nt, target_delta = reciprocal.numerator(target)
    need((ns, delta, nt, target_delta) == (7, 7, 11, 7), 'guard counterexample numerators')
    need(all(2**e * residues[(i + 1) % 2] == 3 * residues[i] + 4 - 7 * bits[i]
             for i, e in enumerate(source)), 'counterexample residual walk closes')
    need((4 * (ns // delta) % 7,) * 2 == (4, 4), 'actual residues differ')
    need(Fraction(nt, target_delta) == Fraction(11, 7), 'proposed target is not ordinary')

    third = layers.run()
    need((third['K'], third['Delta'], third['g'], third['checked']) ==
         (29, 1738366812781, 39409, 293), 'complete retained height-two source domain')
    need(third['rounding_fits'] == 0 and third['affine_fits'] == 1,
         'unshifted failure and unique shifted repair')
    need(Fraction(third['best']['required_width']) == Fraction(1518377620, 1203124727),
         'exact unshifted width obstruction')
    best = third['affine_best']
    need(Fraction(best['affine_width']) == Fraction(4837539564, 5074619333),
         'exact shifted width')
    need(Fraction(best['affine_slope']) == Fraction(18124390929, 10149238666),
         'exact shifted slope')
    need(Fraction(best['affine_offset']) == Fraction(5596749955, 10149238666),
         'exact shifted offset')
    certificate = third['certificate']
    need(tuple(certificate[k] for k in ('a', 'b', 'd', 'N_target', 'target_gcd', 'loss')) ==
         (490870658909, 158001103016, 274877906944, 262423123744019, 39409, 8),
         'retained dyadic certificate')
    need((certificate['min_residue'], certificate['max_residue']) ==
         (4827052893, 267317067357), 'strict remainder bounds')
    need(tuple(certificate['target']) ==
         (1, 1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 4, 1, 1, 1, 3, 1, 1, 3,
          2, 1, 2, 1, 3, 1, 1, 2, 1, 3), 'displayed target word')
    need(3 * certificate['d'] + certificate['a'] + certificate['b'] <
         8 * certificate['d'], 'complete binary label bound for these parameters')
    print('height-two strip census, dyadic certificate and native controls: passed', flush=True)

    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'checks.json').write_text(json.dumps(dict(
        rotation_rows=rotation, reciprocal=first, numerator=second,
        native_bits=native_bits, layers=third), indent=2) + '\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
