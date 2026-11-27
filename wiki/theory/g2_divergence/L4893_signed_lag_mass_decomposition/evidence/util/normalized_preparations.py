"""Minimize carry divided by the full local multiplier, retaining source prices."""

from fractions import Fraction as F
from pathlib import Path
import json
import sys

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
)
BASE = ROOT / 'wiki/theory/g2_divergence'
sys.path.insert(0, str(BASE / 'L4887_bounded_lag_formal_carry_controls/evidence/util'))
from carry import step, ordinary_source, T

HERE = Path(__file__).resolve().parent.parent / 'assets'


def run(ell):
    prior = json.loads((HERE / 'preparation_mass.json').read_text())
    seed = json.loads(
        (
            BASE
            / 'L4890_coupled_quiet_burst_blocks/evidence/assets/accepted_blocks.json'
        ).read_text()
    )['stages'][0]
    entry_word = seed['e'] + ''.join((r['e'] for r in prior if r['ell'] < ell))
    old = next((r for r in prior if r['ell'] == ell))

    def extend(state, e, t):
        a, c, run, start, s, ew, fw = state
        aa, cc, f = step(a, c, e)
        if abs(aa) > 3 or cc >= 0 or (t == 0 and f != 0):
            return None
        if f:
            if not run:
                start = t
            run += 1
            if 3 * run - 2 * start > 12:
                return None
        else:
            run, start = (0, 0)
        return (aa, cc, run, start, s + f, ew + str(e), fw + str(f))

    nodes = [(old['a_start'], old['c_start'], 0, 0, 0, '', '')]
    best = None
    total = 1
    candidates = []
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
            C = -F(end[1], 3 ** max(-end[0], 0))
            lam = F(3 ** end[4], 2 ** (p + ell))
            key = (C / lam, p, end[5])
            candidates.append(
                {
                    'p': p,
                    'a_end': end[0],
                    'c_end': end[1],
                    'input_ones': end[4],
                    'normalized_carry': str(C),
                    'lambda': str(lam),
                    'original_normalized_score': str(C / lam),
                    'e': end[5],
                    'f': end[6],
                }
            )
            if best is None or key < best[0]:
                best = (key, candidates[-1])
        if p == 5 * ell // 4:
            break
        new = {}
        for state in nodes:
            for e in (0, 1):
                child = extend(state, e, p)
                if child is None:
                    continue
                k = child[:4]
                if k not in new or child[4] > new[k][4]:
                    new[k] = child
        total += len(new)
        if not total < 1500000:
            raise AssertionError('incomplete search; never interpret as exclusion')
        nodes = list(new.values())
    if not best is not None:
        raise AssertionError('Exact check failed: best is not None')
    winner = best[1]
    oldlam = F(3 ** old['f'].count('1'), 2 ** len(old['f']))
    oldscore = F(old['normalized_carry_end']) / oldlam
    if not F(winner['original_normalized_score']) <= oldscore:
        raise AssertionError(
            "Exact check failed: F(winner['original_normalized_score']) <= oldscore"
        )
    h0 = ordinary_source(entry_word)
    h1 = ordinary_source(entry_word + winner['e'])
    lift, rem = divmod(h1 - h0, 2 ** len(entry_word))
    if not (rem == 0 and lift >= 0):
        raise AssertionError('Exact check failed: rem == 0 and lift >= 0')
    fixed = json.loads((HERE / 'repair_checks.json').read_text())['ordinary']
    x, y = (T(fixed['n']), fixed['h'])
    t0 = fixed['padding'] + len(entry_word)
    for _ in range(t0):
        x, y = (T(x), T(y))
    actual = ''
    for _ in winner['e']:
        actual += str(y & 1)
        x, y = (T(x), T(y))
    mismatch = next(
        (i for i, (a, b) in enumerate(zip(actual, winner['e'])) if a != b), None
    )
    out = {
        'ell': ell,
        'entry_length': len(entry_word),
        'search_states': total,
        'complete': True,
        'winner': winner,
        'candidates': candidates,
        'old_score': str(oldscore),
        'improvement_factor': str(oldscore / F(winner['original_normalized_score'])),
        'old_preparation_length': old['p'],
        'new_original_lift': lift,
        'new_half_source_bits': h1.bit_length(),
        'old_fixed_original_first_disagreement': mismatch,
    }
    return out
