# ruff: noqa: E402
"""Evidence for the endpoint corrector and original-source controls L4848-L4849.

From the repository root run:
uv run --no-sync python -O <this file's repository-relative path>

Recomputes source9 endpoint relations and certified Haar integrals, source27
parity moments, and exact forcing/weight transport on ternary, signed and
quinary controls. Rational checks support the scalar identities and uniform
error allowances; their all-parameter proofs are on the claim pages.
The grid certificate assumes ordinary binary64 round-to-nearest arithmetic.
Dependencies: Python, NumPy, repository tools. Runtime: a few minutes normally.
--quick retains full coverage. No cached output or private input is read.
This is author evidence; it proves no permanent logarithmic-mass bound.
"""

from fractions import Fraction as Q
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import endpoint
import census_controls
import low_modes
import orbit_data
import phase_certificate
import packet_scan
import transport


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    checker = Checker()
    records = {}
    try:
        spec = json.loads(
            (Path(__file__).resolve().parent / 'assets/witnesses.json').read_text()
        )
        nine = spec['source9']
        if (nine['n'], nine['window'], nine['grid']) != (9, [4, 6], [512, 1024]):
            raise ValueError('The certified source, window and grid are fixed.')
        xs = [9]
        for _ in range(6):
            xs.append(orbit_data.T(xs[-1]))
        if (
            xs != nine['states']
            or [x - 3 * t - 1 for t, x in enumerate(xs[:6])]
            != nine['sheared_exponents']
        ):
            raise ValueError('The shear must be the original source polynomial.')
        expected_controls = {
            ('ternary27', 27, 61, 3, 1),
            ('ternary9', 9, 6, 3, 1),
            ('odd_completion2', 5, 6, 3, 1),
            ('odd_completion4', 85, 10, 3, 1),
            ('odd_completion8', 21845, 18, 3, 1),
            ('power_two', 256, 16, 3, 1),
            ('cycle1', 1, 12, 3, 1),
            ('signed5', 5, 12, 3, -1),
            ('signed17', 17, 22, 3, -1),
            ('quinary7', 7, 20, 5, 1),
        }
        if (
            set(map(tuple, spec['transport_controls'])) != expected_controls
            or len(spec['transport_controls']) != 10
        ):
            raise ValueError('All ten transport controls must be present once.')
        if spec['source27'] != {
            'n': 27,
            'N': 61,
            'r': 8,
            'parity_energies': [5709, 5705],
        }:
            raise ValueError('The weak-scale joining witness is fixed.')
        records['scalar'] = low_modes.exact_checks()
        records['factor_checks'] = endpoint.factors()
        records['tail_checks'] = endpoint.tail_checks()
        checker.check(
            'scalar identities and uniform rational error allowances',
            records['factor_checks'] == 4,
        )
        records['birth'] = endpoint.birth_test()
        checker.check(
            'original terminal relation and rational weak-scale sign',
            records['birth']['eta'] == [0, 0, 0, 18, 768]
            and Q(records['birth']['window_correction_lower']) > 0,
        )
        records['phase'] = phase_certificate.run(nine)
        checker.check(
            'positive endpoint correction with certified grid error',
            records['phase']['certified_lower'] == '1/125',
        )
        records['modes'] = low_modes.source_nine(nine)
        checker.check(
            'three harmonic signs and positive corrector increment',
            records['modes']['potential_delta_certified_lower'] == '1/5',
        )
        records['transport'] = transport.run(spec)
        checker.check(
            'original forcing, endpoint phases, parity weights and root denominators',
            sum(r['exact_points'] for r in records['transport']['controls']) == 30,
        )
        checker.check(
            'positive potential joining and failed unit sigma charge',
            Q(records['transport']['phi_joining']['lower']) > Q(1, 5 * 4**16),
        )
        rows = spec['collision_controls']
        if len(rows) != 17 or spec['packet_scan_limit'] != 5000:
            raise ValueError('The retained census must include all stated controls.')
        records['collision_controls'] = []
        for n, N, a, c, expected_pairs, expected_pd in rows:
            record = census_controls.row(n, N, a, c)
            if record['P'] != expected_pairs or record.get('full_pd') != expected_pd:
                raise AssertionError('Exact collision or full-pd census mismatch')
            records['collision_controls'].append(record)
        records['rational_innovations'] = census_controls.rational_innovations()
        checker.check(
            'completed-source collision controls and exact innovation identity',
            records['rational_innovations'] == 1440,
        )
        records['packet_scan'] = packet_scan.scan(spec['packet_scan_limit'])
        scan = records['packet_scan']
        checker.check(
            'finite packet census with no qualified periodic-tail cut',
            scan['tested'] == 8603
            and scan['tail_tested'] == 0
            and scan['witness'] is None
            and scan['smallest']['coefficient'] == 6,
        )
    except Exception as exc:
        checker.check(
            'all required mathematical obligations completed', False, str(exc)
        )
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        (args.outdir / 'checks.json').write_text(json.dumps(records, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
