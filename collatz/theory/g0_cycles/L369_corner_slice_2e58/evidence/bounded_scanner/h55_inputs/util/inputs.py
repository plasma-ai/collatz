"""Pinned numerical premise and h55 band geometry; no orbit discovery code."""

import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path

HOME = Path(__file__).resolve().parents[1]
SCANNER = HOME.parent
H = 55
CAP = 3000
MAX_CANDIDATES = 6_000_000
F = 11235001691093021257301
K = 205632218873398596256
A = 325919355854421968365
T220 = 18930940399825943773785868528385173381412855408591382486875209016615974114677694156619185
TOP = F + (1 << H)
ODDS = 1 << (H - 1)
PINS = {
    SCANNER / 'util/certified.py': 'c1bfb9091bc7d023a7ee807e2d94de42097b4e694fafe2d1ed2408f1c0a3995b',
    SCANNER.parent / 'util/corner_kernel.py': '7dc9324029f71ab0f32f863878fa8bd7b96a94654104f7c067984457a8d9162b',
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    """Preserve the difference between JSON integers, booleans and strings."""
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)


@lru_cache(maxsize=1)
def constants():
    """Re-execute the accepted derivation once in each new process."""
    for path, digest in PINS.items():
        require(hashlib.sha256(path.read_bytes()).hexdigest() == digest,
                f'numerical premise identity changed: {path.name}')
    path = SCANNER / 'util/certified.py'
    spec = importlib.util.spec_from_file_location('_h55_numerical_premise', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.constants()


def band_rows(c):
    """Clipped bands in increasing integer order, including empty odd classes."""
    edges = [None, *map(int, c['edges'])]
    require(edges[200] == F and edges[1] >= TOP, 'band range does not cover h55')
    rows = []
    previous = F
    for r in range(199, 0, -1):
        low, high = max(F, edges[r + 1]), min(TOP, edges[r])
        if low >= high:
            continue
        require(low == previous, 'band gap or overlap')
        previous = high
        modulus = 1 << (r + 1)
        rows.append({
            'r': r, 'lo_exclusive': str(low - F), 'hi_inclusive': str(high - F),
            'odd_count': str((high + 1) // 2 - (low + 1) // 2),
            'candidate_count': (high + 1) // modulus - (low + 1) // modulus,
        })
    require(previous == TOP, 'bands do not reach h55 upper endpoint')
    require(sum(int(row['odd_count']) for row in rows) == ODDS,
            'bands do not account for all odd integers')
    return rows


def band_candidates(rows):
    """Enumerate the band congruences, without using any exact-z progression."""
    for row in rows:
        modulus = 1 << (row['r'] + 1)
        low, high = F + int(row['lo_exclusive']), F + int(row['hi_inclusive'])
        x = ((low + 1) // modulus + 1) * modulus - 1
        count = 0
        while x <= high:
            yield x
            count += 1
            x += modulus
        require(count == row['candidate_count'], 'band emitted count differs')


def input_record(cap=CAP):
    """The one new domain; its expected count is computed, never looked up."""
    require(type(cap) is int and 1 <= cap <= CAP and cap <= K - 172,
            'cap must be an integer from 1 through 3000')
    c = constants()
    count = sum(row['candidate_count'] for row in band_rows(c))
    return {
        'map': 'shortcut_T', 'depth_unit': 'odd_to_odd_blocks',
        'height_log2': H, 'height': str(1 << H), 'cap': cap,
        'left_exclusive': str(F), 'right_inclusive': str(TOP),
        'whole_slice_odd_count': str(ODDS), 'expected_candidates': count,
        'constants': c,
    }


def scanner_input(path, inputs):
    c = inputs['constants']
    fields = ['H55_SCAN_INPUT_1', c['K'], c['A'], c['floor_T_prime'],
              c['T_lo_2e400'], c['T_hi_2e400'], c['T_lo_2e220'],
              str(inputs['expected_candidates']), *c['edges']]
    path.write_text('\n'.join(fields) + '\n', encoding='ascii')
