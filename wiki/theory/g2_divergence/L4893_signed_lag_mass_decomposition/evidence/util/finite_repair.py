"""Replay burst identities, the fixed ordinary realization and native controls."""

from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
)
BASE = ROOT / 'wiki/theory/g2_divergence'
sys.path.insert(0, str(BASE / 'L4887_bounded_lag_formal_carry_controls/evidence/util'))
from carry import step, T, ordinary_source, complete_pair

HERE = Path(__file__).resolve().parent.parent / 'assets'


def run():
    measurements = json.loads((HERE / 'attack_checks.json').read_text())
    burst_checks = 0
    for case in ('895_bit', '963_bit'):
        for row in measurements['ordinary'][case]['bursts']:
            A, d = (row['lag_start'], row['ell'])
            iz = row['interruptions']
            z = F(2, 3)
            predicted = (
                2 * (F(3) ** A - 1)
                - 4 * sum((3**k * z**i for k, i in enumerate(iz)), F(0))
                + 2 * (3 ** len(iz) - F(3) ** A) * z**d
            )
            if not predicted == F(row['mass']):
                raise AssertionError("Exact check failed: predicted == F(row['mass'])")
            burst_checks += 1
    assets = BASE / 'L4890_coupled_quiet_burst_blocks/evidence/assets'
    first = json.loads((assets / 'accepted_blocks.json').read_text())['stages'][0]
    new = [
        row
        for row in json.loads((HERE / 'preparation_mass.json').read_text())
        if 'e' in row
    ]
    stages = [first] + new
    word = ''.join((row['e'] for row in stages))
    fword = ''.join((row['f'] for row in stages))
    if not len(word) == len(fword):
        raise AssertionError('Exact check failed: len(word) == len(fword)')
    a, c = (1, 0)
    cut_rows = []
    clock = 0
    G = F(1)
    for row in stages:
        if not (a, c) == (row['a_start'], row['c_start']):
            raise AssertionError(
                "Exact check failed: (a, c) == (row['a_start'], row['c_start'])"
            )
        cut_rows.append(
            {
                'ell': row['ell'],
                'clock': clock,
                'normalized_defect_partial': str(F(c, 3 ** max(-a, 0)) / G),
            }
        )
        run = start = score = 0
        for j, (e, f) in enumerate(zip(row['e'], row['f'])):
            if j == row['p']:
                if not a == 3:
                    raise AssertionError('Exact check failed: a == 3')
            aa, cc, ff = step(a, c, int(e))
            if not (ff == int(f) and cc < 0 and (abs(aa) <= 3)):
                raise AssertionError(
                    'Exact check failed: ff == int(f) and cc < 0 and (abs(aa) <= 3)'
                )
            if f == '1':
                if run == 0:
                    start = j
                run += 1
                score = max(score, 3 * run - 2 * start)
            else:
                run = 0
            G *= F(3**ff, 2)
            a, c = (aa, cc)
        if not (score <= 12 and row['f'][0] == '0'):
            raise AssertionError(
                "Exact check failed: score <= 12 and row['f'][0] == '0'"
            )
        if not (a, c) == (row['a_end'], row['c_end']):
            raise AssertionError(
                "Exact check failed: (a, c) == (row['a_end'], row['c_end'])"
            )
        clock += len(row['e'])
    padding = 0
    while True:
        A = 1
        valid = True
        for t, f in enumerate('1' + '1' * padding + fword, 1):
            A *= 3 if f == '1' else 1
            if A < 2**t:
                valid = False
                break
        if valid:
            break
        padding += 1
    original_word = '1' * padding + word
    h0 = ordinary_source(original_word)
    selected = None
    for lift in range(6):
        h = h0 + lift * 2 ** len(original_word)
        n = 2 * h + 1
        if n % 3 != 1:
            continue
        x, y = (T(n), h)
        for _ in original_word:
            x, y = (T(x), T(y))
        if x % 2 == 0:
            selected = (n, h, lift)
            break
    if not selected is not None:
        raise AssertionError('Exact check failed: selected is not None')
    n, h, lift = selected
    xs, ys, states, DX, DY = complete_pair(n)
    if not min(xs[: len(original_word) + 1]) >= n:
        raise AssertionError(
            'Exact check failed: min(xs[:len(original_word) + 1]) >= n'
        )
    if not ''.join((str(y & 1) for y in ys[: len(original_word)])) == original_word:
        raise AssertionError(
            "Exact check failed: ''.join((str(y & 1) for y in ys[:len(original_word)])) == original_word"
        )
    if (
        not ''.join((str(x & 1) for x in xs[: len(original_word)]))
        == '1' * padding + fword
    ):
        raise AssertionError(
            "Exact check failed: ''.join((str(x & 1) for x in xs[:len(original_word)])) == '1' * padding + fword"
        )
    for row in cut_rows:
        t = row['clock'] + padding
        row['actual_clock'] = t
        row['full_D_X'] = DX[t]
        row['full_D_Y'] = DY[t]
    if not all((row['full_D_X'] <= 12 for row in cut_rows)):
        raise AssertionError(
            "Exact check failed: all((row['full_D_X'] <= 12 for row in cut_rows))"
        )
    for m, b in ((3, 1), (3, -1), (5, 1)):
        shift = F(b, m - 1)
        kick = shift / 2
        for x in range(1, 101):
            f = x & 1
            nx = (m * x + b) // 2 if f else x // 2
            if not F(nx) + shift == F(m**f, 2) * (x + shift) + kick:
                raise AssertionError(
                    'Exact check failed: F(nx) + shift == F(m ** f, 2) * (x + shift) + kick'
                )
    cycle = (5, 7, 10)
    phi = (F(18), F(26), F(38))
    for i, x in enumerate(cycle):
        if not ((3 * x - 1) // 2 if x & 1 else x // 2) == cycle[(i + 1) % 3]:
            raise AssertionError(
                'Exact check failed: ((3 * x - 1) // 2 if x & 1 else x // 2) == cycle[(i + 1) % 3]'
            )
        if not phi[(i + 1) % 3] == F(3 ** (x & 1), 2) * phi[i] - 1:
            raise AssertionError(
                'Exact check failed: phi[(i + 1) % 3] == F(3 ** (x & 1), 2) * phi[i] - 1'
            )
        if not x - F(1, 2) - phi[i] / 4 == 0:
            raise AssertionError('Exact check failed: x - F(1, 2) - phi[i] / 4 == 0')
    out = {
        'burst_formula_checks': burst_checks,
        'ordinary': {
            'n': n,
            'h': h,
            'n_bits': n.bit_length(),
            'padding': padding,
            'lift': lift,
            'prefix_pair_clocks': len(original_word),
            'terminal_state': list(states[-1]),
            'complete_pair_clocks': len(states),
            'whole_original_floor': True,
            'all_full_input_cut_depths_at_most_12': True,
            'cuts': cut_rows,
        },
        'source_stabilized_at_any_extension': any(
            (row['original_lift'] == 0 for row in new)
        ),
        'native_cycle_potentials': [str(v) for v in phi],
    }
    return out
