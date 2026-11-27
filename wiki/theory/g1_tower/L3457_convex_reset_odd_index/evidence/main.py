# evidence: full
"""Complete binary-prefix kernel, odd image index, and actual shortcut orbit."""

import importlib.util
import json
from pathlib import Path

from tools import Checker, evidence_parser

_spec = importlib.util.spec_from_file_location(
    'contact_exact',
    Path(__file__).resolve().parents[2]
    / 'L3453_contact_defect_image_update/evidence/util/exact.py',
)
ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ex)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    ex.CHECKER = checker
    z = json.loads((Path(__file__).parent / 'assets/binary_prefix.json').read_text())
    c = ex.prefix_series(z['depths'], z['gaps'], 86)
    ex.check(c == ex.binary(86), 'exact determinant-defined binary prefix')
    rows = []
    for pair in z['pairs']:
        row = []
        for name in ('P', 'Q'):
            poly = [0] * 38
            for j, v in pair[name]:
                poly[j] = v
            row.extend(poly)
        rows.append(row)
    ex.full_check(rows, c, 37, 74)
    C = ex.fmpz_mat([[c[k - j] for k in range(38, 74)] for j in range(2, 38)])
    ex.check(int(C.det()) == -(2**96), 'displayed full-rank constraint minor')
    ex.check(
        [max(map(abs, r)) for r in rows] == [4, 60], 'small complete coefficient basis'
    )
    R = [
        a - b
        for a, b in zip(
            ex.conv(rows[0][:38], rows[1][38:]), ex.conv(rows[1][:38], rows[0][38:])
        )
    ]
    ex.check(R == [0] * 74 + [-160], 'exact monomial Casoratian')
    im = ex.image(rows, 37)
    ex.check(
        ex.index(im) == 5 * 2**79 and ex.precision(c, im) == 79,
        'full odd index and common precision',
    )
    for row in rows:
        A, B = ex.evaluate(row, 37)
        ex.check(
            abs(A) + 243 * abs(B) < 2**79,
            'both actual basis rows have short paid output',
        )
    w = ex.realize(z['depths'], z['gaps'])
    ex.check(
        w
        == dict(
            M=z['original_bank'], x0=z['original_state'], S=z['S'], T=z['T'], E=z['E']
        ),
        'retained positive original bank and clocks',
    )
    ex.check(
        min(ex.v2(A + 243 * w['M'] * B) for A, B in im) == 79,
        'same-bank actual precision',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
