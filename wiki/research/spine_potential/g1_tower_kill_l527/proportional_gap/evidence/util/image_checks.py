"""Reconstruct source-image witnesses, local jets and exact countermodels."""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from . import descent_stabilizer, image_countermodel, image_reduction, odd_factorial
from .exact import require
from .image_exterior import data
from .odd_bank import odd_bank, two_content
from .odd_modular import local
from .residue_escape import controls


def run(checker, quick=False):
    assets = Path(__file__).resolve().parents[1] / 'assets'
    cases = [(h, 3, 1) for h in (4, 8, 10, 12, 20, 40, 64)]
    cases += [(4, 3, -1), (4, 5, 1)]
    expected = {
        4: (611, 469, 142),
        8: (1670, 1167, 503),
        10: (2375, 1631, 744),
        12: (3205, 2162, 1043),
        20: (7708, 5016, 2692),
        40: (27341, 17246, 10095),
        64: (66691, 41518, 25173),
    }
    for h, a, eta in cases:
        if quick and h > 10:
            continue
        witness = json.loads((assets / f'quotient_h{h}_{a}_{eta}.json').read_text())
        record, primitive = image_reduction.run(h, a, eta)
        require(
            primitive == [int(x, 16) for x in witness['primitive_hex']],
            'source-derived primitive witness',
        )
        require(gcd(*primitive) == 1, 'complete content division')
        require(
            record['exact_separation'] and record['conservative_exact_separation'],
            'both exact bad-lattice separations',
        )
        require(
            record['primitive_lower'] == record['primitive_value'],
            'exact nonzero compatible-bank value',
        )
        require(
            record['primitive_margin'] > 0 and not record['integer_root'],
            'finite margin and integer escape',
        )
        if a == 3:
            require(
                record['primitive_constant_v3'] == 0
                and record['primitive_leading_v3'] > 0,
                'primitive three-residue escape',
            )
            require(
                tuple(
                    record[key]
                    for key in (
                        'primitive_value',
                        'primitive_norm_bits',
                        'primitive_margin',
                    )
                )
                == expected[h],
                'stated finite image values',
            )
        else:
            require(record['primitive_margin'] == 66, 'multiplier-five image control')
        checker.check(
            f'h={h},a={a},eta={eta}: reconstructed actual image, both shortest-vector separations, full content and independent bank',
            True,
        )
        print(json.dumps(record), flush=True)

    for precision, value in ((1, 15790), (2, 1980997654), (3, 105272449506403)):
        rho = odd_bank(50857, precision)
        require(rho == value, 'independent regularized root')
        require(odd_bank(50857, precision, 2) == rho, 'block refinement')
        require(
            odd_bank(50857, precision, eta=-1) == (-rho) % (50857**precision),
            'sign reversal',
        )
    checker.check('three regularized odd-place jets and block refinement', True)
    h10, rows, _ = data(10, raw=True)
    require(
        h10['output_common_content'] == 2,
        'cyclic divisor is not common coefficient content',
    )
    require(
        any(c1 % 50857 for c1, _c0 in rows), 'leading coordinate has an odd-place unit'
    )
    local_cases = [(h, 50857, 4, 1, 3, 1, h // 10) for h in (8, 10, 20)]
    local_cases += [(29, 7, 12, 3, 3, 1, 1), (30, 7, 12, 3, 3, 1, 2)]
    if not quick:
        local_cases += [
            (h, 7, 32, 3, 3, 1, order) for h, order in ((209, 14), (210, 16), (211, 16))
        ]
        local_cases += [(210, 7, 32, 3, 3, -1, 16)]
        local_cases += [
            (h, 7, 32, 1, 5, 1, order) for h, order in ((69, 14), (70, 16), (71, 16))
        ]
    for h, prime, accuracy, ell, a, eta, order in local_cases:
        record = local(h, prime, accuracy, ell, a, eta)
        require(record['det_order'] == order, 'exact modular image index')
        if h == 210 and eta == 1:
            require(record['rho'] == 27170515436801, 'first factorial-jump root')
        checker.check(
            f'h={h},p={prime},a={a},eta={eta}: modular image and independent Newton root',
            True,
        )
        print(json.dumps(record), flush=True)
    two_content()
    checker.check(
        'canonical least term through order twenty and inverse construction at 1,2,4,6',
        True,
    )
    odd_factorial.run()
    checker.check(
        'Gaussian-factorial Newton degrees, exact first factorial gain and supplier price',
        True,
    )
    descent_stabilizer.stabilizer()
    checker.check('scalar descent stabilizer: rank nineteen and minor 112', True)
    image_countermodel.run()
    checker.check(
        'integer-root countermodels with actual odd-place jets at orders ten and twenty',
        True,
    )
    controls()
    checker.check('both genuine cyclic controls in their integer charts', True)
