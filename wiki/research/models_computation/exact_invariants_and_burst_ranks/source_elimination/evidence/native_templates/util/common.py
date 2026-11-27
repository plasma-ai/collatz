"""Source-relative inputs and checked ternary exponent lifting.

The returned dictionary contains exact least exponents through the last
computed trit. With a ceiling, later entries are only certified lower bounds:
the least representatives are nondecreasing, and the saved value has already
reached the ceiling. Such entries must only be used to exclude a tail. Without
a ceiling every returned entry is exact. Precision exhaustion is an error.
All arithmetic is integral; no assertion depends on Python's optimization flag.
"""

from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
EVIDENCE_ROOT = HERE.parent
FIXED_SOURCE = EVIDENCE_ROOT / 'late_boundary/assets/fixed_source.json'
TRITS = 240


def need(condition, message):
    if not condition:
        raise ValueError(message)


def load_source():
    data = json.loads(FIXED_SOURCE.read_text())
    need((data['N0'], data['P'], data['D'], data['C0']) ==
         (181549864782, 188286357654, 3**23, 452462283127),
         'unchanged exponential source family')
    need(data['j'] ==
         1459496671757834122103436258709470307111638647474261862182822545006511862668855,
         'unchanged ordinary source')
    need(data['P'] == 2*data['D'] and data['calibration_j'] == 25,
         'source period and calibration')
    need(data['calibration_word'] ==
         'OOOEEOOEOOEOOEOOEOOEOOEOOEOOEOEEOOOEOOOO',
         'held calibration word')
    return data


DATA = load_source()


@lru_cache(maxsize=None)
def lift_context(trits):
    need(isinstance(trits, int) and trits >= 1, 'positive lifting precision')
    powers = tuple(3**i for i in range(trits+1))
    modulus = powers[-1]
    inverses = []
    for i in range(trits-1):
        generator = pow(4, powers[i], modulus)
        need(generator % powers[i+2] == 1+powers[i+1],
             'direct ternary digit generator identity')
        inverse = pow(generator, -1, modulus)
        need(generator*inverse % modulus == 1, 'generator inverse')
        inverses.append(inverse)
    return powers, modulus, tuple(inverses)


class LiftRows(dict):
    """Integer-keyed values with explicit exact/cutoff semantics."""

    exact_through = 0
    cutoff_lower = None


def lift_exponents(target, trits, ceiling=None):
    """Least b with 2**b=target mod 3**m, or certified cutoff lower bounds."""
    powers, modulus, inverses = lift_context(trits)
    target %= modulus
    need(target % 3 != 0, 'unit logarithm target')
    need(ceiling is None or isinstance(ceiling, int) and ceiling > 0,
         'positive cutoff ceiling')
    b = 0 if target % 3 == 1 else 1
    unit = target*pow(2, -b, modulus) % modulus
    rows = LiftRows({1: b})

    def finish(m, cut):
        need(0 <= b < 2*powers[m-1], 'least representative range')
        need(pow(2, b, powers[m]) == target % powers[m],
             'independent terminal logarithm congruence')
        rows.exact_through = m
        if cut:
            need(b >= ceiling, 'certified cutoff reached')
            rows.cutoff_lower = b
            for later in range(m+1, trits+1):
                rows[later] = b
        return rows

    if ceiling is not None and b >= ceiling:
        return finish(1, True)
    for m in range(2, trits+1):
        old = b
        need((unit-1) % powers[m-1] == 0, 'cancelled lower ternary digits')
        digit = ((unit-1)//powers[m-1]) % 3
        b += 2*digit*powers[m-2]
        for _ in range(digit):
            unit = unit*inverses[m-2] % modulus
        need(unit % powers[m] == 1, 'new ternary digit cancelled')
        need(old <= b < 2*powers[m-1], 'monotone least exponent in its range')
        rows[m] = b
        if ceiling is not None and b >= ceiling:
            return finish(m, True)
    if ceiling is not None:
        raise ValueError('increase precision: no certified cutoff')
    return finish(trits, False)


def lift_controls():
    """Compare every small unit against direct powers, and check saturation."""
    checks = 0
    for trits in range(1, 7):
        modulus = 3**trits
        value = 1
        for exponent in range(2*3**(trits-1)):
            got = lift_exponents(value, trits)
            need(got[trits] == exponent and got.exact_through == trits,
                 'exhaustive small unit logarithm')
            for m in range(1, trits+1):
                need(pow(2, got[m], 3**m) == value % (3**m),
                     'every small-unit trit replay')
            value = 2*value % modulus
            checks += 1
    for exponent in (2, 17, 300, DATA['N0'], DATA['N0']+DATA['P']*DATA['j']):
        target = pow(2, exponent, 3**TRITS)
        ceiling = max(2, exponent//3)
        exact = lift_exponents(target, TRITS)
        cut = lift_exponents(target, TRITS, ceiling)
        need(cut.cutoff_lower is not None and cut.cutoff_lower >= ceiling,
             'cutoff metadata')
        for m in range(1, TRITS+1):
            if m <= cut.exact_through:
                need(cut[m] == exact[m], 'exact prefix before saturation')
            else:
                need(ceiling <= cut[m] <= exact[m], 'saturated lower bound only')
    return dict(exhaustive_small_units=checks, cutoff_controls=5)
