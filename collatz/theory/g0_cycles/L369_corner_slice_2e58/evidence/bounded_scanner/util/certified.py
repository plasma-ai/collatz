"""Rebuild the supplied certified constants; share no enumeration or kill code.

The constant derivation is deliberately the one commissioned in L369. The
compiled scanner and Python checker implement their own enumeration and orbit
acceptance. See the bounded_scanner contract for this common dependency.
"""

import importlib.util
from functools import lru_cache
from pathlib import Path

K = 205632218873398596256
A = 325919355854421968365
FLOOR = 11235001691093021257301
T220 = 18930940399825943773785868528385173381412855408591382486875209016615974114677694156619185
EXPECTED = {50: 332, 54: 581384}
CAP = 3000


def require(condition, message):
    """Raise on failure, including under python -O."""
    if not condition:
        raise ValueError(message)


@lru_cache(maxsize=1)
def constants():
    """Re-execute integer series and all edge tie audits; never read a cache."""
    path = Path(__file__).resolve().parents[2] / 'util' / 'corner_kernel.py'
    spec = importlib.util.spec_from_file_location('_l369_constants', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require((module.K, module.A, module.B, module.SB) == (K, A, 520, 400),
            'reference constant contract changed')
    lo, hi, lam_lo, lam_hi = module.t_sandwich()
    require(lo > 0 and lo <= hi, 'invalid sandwich')
    require(lo >> 400 == hi >> 400 == FLOOR, 'floor not certified')
    require(lo >> 180 == hi >> 180 == T220, '220-bit constant not certified')
    require((lam_lo * 10**32) >> 520 == (lam_hi * 10**32) >> 520 == 8900755224,
            'Lambda decimal identity differs')
    require(lam_lo > 0 and 2**100 * 2**171 < 3**171,
            'positivity or BUDGET tail guard failed')
    # The smallest possible eta dominates the neglected correction.
    scale = 1 << 400
    require(((FLOOR + 1) * scale - hi) * (1 << 75) > hi,
            'eta lower bound 2^-75 failed')
    require(K // 3 > 999 and 2 * 2**3 < 3**3, 'floor correction failed')
    # eta >= 2^-75 implies q^K*(1+eta)/eta < 2^-999*(1+2^75).
    require((1 + (1 << 75)) * (1 << 90) < (1 << 999),
            'keep slack does not dominate the correction')
    edges = module.certified_edges(lo, hi, 200, 84)
    require(edges[200] == FLOOR, 'band partition does not reach the floor')
    require(all(edges[r] >= edges[r + 1] for r in range(1, 200)),
            'edges are not monotone')
    return {
        'K': str(K), 'A': str(A), 'log_bits': 520, 'sandwich_bits': 400,
        'budget_scale_bits': 220, 'keep_slack_bits': 90, 'budget_guard_bits': 100,
        'edge_margin_bits': 84, 'edge_max': 200,
        'lambda_lo_2e520': str(lam_lo), 'lambda_hi_2e520': str(lam_hi),
        'T_lo_2e400': str(lo), 'T_hi_2e400': str(hi),
        'floor_T_prime': str(FLOOR), 'T_lo_2e220': str(T220),
        'edges': [str(edges[r]) for r in range(1, 201)],
    }


def input_record(height_log2, cap=CAP):
    """Only the two complete commissioned slices are valid domains."""
    require(type(height_log2) is int and height_log2 in EXPECTED,
            'only height exponents 50 and 54 are supported')
    require(type(cap) is int and 1 <= cap <= CAP and cap <= K - 172,
            'cap must be an integer from 1 through 3000')
    height = 1 << height_log2
    return {
        'map': 'shortcut_T', 'depth_unit': 'odd_to_odd_blocks',
        'height_log2': height_log2, 'height': str(height), 'cap': cap,
        'left_exclusive': str(FLOOR), 'right_inclusive': str(FLOOR + height),
        'whole_slice_odd_count': str(height // 2),
        'expected_candidates': EXPECTED[height_log2], 'constants': constants(),
    }


def write_scanner_input(path, inputs):
    """Write the strictly ordered decimal input protocol consumed by C."""
    c = inputs['constants']
    fields = ['L369_INPUT_V1', c['K'], c['A'], c['floor_T_prime'],
              c['T_lo_2e400'], c['T_hi_2e400'], c['T_lo_2e220'], *c['edges']]
    path.write_text('\n'.join(fields) + '\n', encoding='ascii')
