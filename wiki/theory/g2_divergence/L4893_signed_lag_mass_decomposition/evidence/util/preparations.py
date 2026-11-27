"""Complete finite preparation searches at the retained starting states."""

from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
)
BASE = ROOT / 'wiki/theory/g2_divergence'
sys.path.insert(0, str(BASE / 'L4887_bounded_lag_formal_carry_controls/evidence/util'))
from carry import step, ordinary_source


def extend(state, e, t):
    a, c, run, start, ew, fw = state
    aa, cc, f = step(a, c, e)
    if abs(aa) > 3 or cc >= 0 or (t == 0 and f != 0):
        return None
    if f:
        if run == 0:
            start = t
        run += 1
        if 3 * run - 2 * start > 12:
            return None
    else:
        run, start = (0, 0)
    return (aa, cc, run, start, ew + str(e), fw + str(f))


def test(a, c, ell, cap=1000000):
    nodes = [(a, c, 0, 0, '', '')]
    best, candidates, total, complete = (None, 0, 1, True)
    for p in range(5 * ell // 4 + 1):
        for state in nodes:
            if state[0] != 3:
                continue
            end = state
            for j in range(ell):
                end = extend(end, 1, p + j)
                if end is None:
                    break
            if end is None or (end[0] == -3 and end[1] & 1):
                continue
            candidates += 1
            C = -F(end[1], 3 ** max(-end[0], 0))
            key = (C, p, end[4])
            if best is None or key < best[0]:
                best = (key, end)
        if p == 5 * ell // 4:
            break
        new = {}
        for state in nodes:
            for e in (0, 1):
                child = extend(state, e, p)
                if child is not None:
                    new.setdefault(child[:4], child)
        if total + len(new) > cap:
            complete = False
            break
        nodes = list(new.values())
        total += len(nodes)
    out = {
        'ell': ell,
        'a_start': a,
        'c_start': c,
        'complete_finite_search': complete,
        'states': total,
        'candidates': candidates,
        'last_preparation_depth': p,
    }
    if best:
        key, end = best
        out.update(
            {
                'p': key[1],
                'a_end': end[0],
                'c_end': end[1],
                'normalized_carry_end': str(key[0]),
                'e': end[4],
                'f': end[5],
            }
        )
    return out


def run():
    assets = BASE / 'L4890_coupled_quiet_burst_blocks/evidence/assets'
    stages = json.loads((assets / 'accepted_blocks.json').read_text())['stages']
    seed = stages[0]
    a, c = (seed['a_end'], seed['c_end'])
    word = seed['e']
    last_h = ordinary_source(word)
    out = []
    for ell in range(7, 29):
        row = test(a, c, ell)
        if 'e' not in row:
            out.append(row)
            break
        h = ordinary_source(word + row['e'])
        if not (h - last_h) % 2 ** len(word) == 0:
            raise AssertionError(
                'Exact check failed: (h - last_h) % 2 ** len(word) == 0'
            )
        row['original_lift'] = (h - last_h) // 2 ** len(word)
        row['half_source_bits'] = h.bit_length()
        word += row['e']
        a, c, last_h = (row['a_end'], row['c_end'], h)
        out.append(row)
        if not row['complete_finite_search']:
            break
    return out
