"""Replay complete zero-exit covers and separate, nonexhaustive return tests.

From the repository root:
  uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence/main.py

Exact integers and Fractions check 644 covering cylinders, physical rows,
guarded ranks and controls. Only adjacent assets are read; no output is
written. Runtime is below one second. The 24 boundary returns are tested
individually and provide no completeness assertion. Checks survive -O.
"""

import json
from fractions import Fraction as F
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
INTERNAL = {
    (4, 5820), (5, 18970), (5, 19255), (5, 21370),
    (6, 101175), (6, 102695), (6, 110375), (6, 110780),
    (6, 151740), (7, 766140), (7, 771840), (7, 1214095),
}
BOUNDARY = {(8, 6400640), (8, 10394775)}
RATIONAL_CONTROL_STATES = {(1, 40), (2, 855)}
# These are the held L2766 bases actually used by these certificates.
BASE = {(1, 0), (2, 0), (3, 160), (3, 295), (4, 1440), (4, 1575), (4, 3420)}
RESIDUAL = {(2, 40), (2, 60), (3, 215)}  # L10112


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ValueError(message)


def v2(value):
    require(value != 0, 'finite nonzero valuation')
    return (abs(value) & -abs(value)).bit_length() - 1


def physical(linear, constant, word):
    for exponent in word:
        require(exponent > 0 and exponent % 3 == 1, 'permitted physical exponent')
        modulus = 2**exponent
        require(3*linear % modulus == 0 and (3*constant+5) % modulus == 0,
                'whole-cylinder physical divisibility')
        linear, constant = 3*linear//modulus, (3*constant+5)//modulus
        require(linear % 2 == 0 and constant % 2 == 1,
                'exact valuation on every cylinder point')
    return linear, constant


def starts(level, offset, residue, bits):
    return ((14*2**bits, 14*residue-5),
            (14*8**level*2**bits, 14*(8**level*residue-offset)-5))


def target_map(level, offset, row, target):
    residue, bits = row['residue'], row['bits']
    require(row['step'] > 0 and len(row['word']) == 2
            and all(len(w) == row['step'] for w in row['word']),
            'positive equal physical clock')
    values = sorted(physical(*start, word) for start, word in
                    zip(starts(level, offset, residue, bits), row['word']))
    (linear, constant), (high_linear, high_constant) = values
    new_level, new_offset = target
    require(high_linear == 8**new_level*linear, 'target slope ratio')
    require(8**new_level*(constant+5)-(high_constant+5) == 14*new_offset,
            'target offset identity')
    slope = F(linear, 14*2**bits)
    intercept = F(constant+5, 14)-slope*residue
    require((slope, intercept) == (F(row['slope']), F(row['const'])),
            'recorded low-coordinate map')
    return slope, intercept


def held_consumer(target):
    level, offset = target
    if 21*offset == 5*(8**level-1) or (level % 2 == 1 and offset == 0):
        return True  # L2758, ordinary coalescence or impossibility
    while level >= 2 and offset % 64 == 15:
        level, offset = level-2, (offset-15)//64
    return (level, offset) in BASE | RESIDUAL


def minimum_input(level, offset, residue, bits):
    floor = max(1, (offset+8**level)//8**level)
    return residue+max(0, (floor-residue+2**bits-1)//2**bits)*2**bits


def guarded_rank(level, offset, row, target, slope, intercept):
    first = minimum_input(level, offset, row['residue'], row['bits'])
    coefficient = 2**target[0]*slope-2**level
    constant = 2**target[0]*intercept
    require(coefficient < 0, 'negative rank difference coefficient')
    require(coefficient*first+constant < 0, 'strict rank at least positive input')


def replay_cover(record):
    level, offset = record['l'], record['a']
    source = (level, offset)
    seed, seed_bits = record['seed']
    require((seed, seed_bits) == ((9, 4) if source == (4, 0) else (0, 0)),
            'specified complete source domain')
    leaves = record['leaves']
    for leaf in leaves:
        r, b = leaf['residue'], leaf['bits']
        require(b >= seed_bits and 0 <= r < 2**b
                and (r-seed) % 2**seed_bits == 0, 'canonical source subcylinder')
    for left, right in combinations(leaves, 2):
        require((left['residue']-right['residue'])
                % 2**min(left['bits'], right['bits']) != 0, 'disjoint covering leaves')
    require(sum((F(1, 2**x['bits']) for x in leaves), F(0)) == F(1, 2**seed_bits),
            'complete source mass')
    transitions = {(x['residue'], x['bits']): x for x in record['transitions']}
    returns = {(x['residue'], x['bits']): x for x in record['returns']}
    require(len(transitions) == len(record['transitions'])
            and len(returns) == len(record['returns']), 'unique nonrejecting leaves')
    seen_transitions, seen_returns = set(), set()
    internal_count = 0
    for leaf in leaves:
        key = leaf['residue'], leaf['bits']
        if leaf['kind'] == 'reject':
            require(leaf['path'] in (0, 1), 'specified rejected physical path')
            linear, constant = physical(*starts(level, offset, *key)[leaf['path']], leaf['word'])
            exponent = v2(3*constant+5)
            require(exponent == leaf['valuation'] and exponent < v2(linear)
                    and exponent % 3 != 1, 'forced forbidden valuation')
        elif leaf['kind'] == 'return':
            row = returns[key]
            require(source in RATIONAL_CONTROL_STATES and row['oldstep'] == 0
                    and tuple(row['signature']) == source, 'only the two stated control loops')
            slope, intercept = target_map(level, offset, row, source)
            expected = (144, F(5, 16)) if source == (1, 40) else (132, F(45, 64))
            require((key, slope, intercept, row['step'])
                    == ((expected[0], 8), F(243, 256), expected[1], 5),
                    'exact recurrent domain and map')
            guarded_rank(level, offset, row, source, slope, intercept)
            seen_returns.add(key)
        else:
            require(leaf['kind'] == 'transition', 'every leaf has an established outcome')
            row = transitions[key]
            target = tuple(row['target'])
            slope, intercept = target_map(level, offset, row, target)
            if source in RATIONAL_CONTROL_STATES:
                require(held_consumer(target), 'control-state exits enter held consumers')
            elif source == (4, 0):
                require(target == (7, 771840) and key == (873, 13)
                        and (slope, intercept) == (F(81, 8192), F(3015, 8192)),
                        'the unique level-four source exit')
            elif target in INTERNAL:
                guarded_rank(level, offset, row, target, slope, intercept)
                internal_count += 1
            else:
                require(target in BOUNDARY or held_consumer(target),
                        'every external exit is declared')
            seen_transitions.add(key)
    require(seen_transitions == set(transitions) and seen_returns == set(returns),
            'every recorded nonrejecting leaf used')
    return len(leaves), internal_count


def controls(covers):
    # The actual rational fixed pairs must survive the same physical words.
    for source, value in (((1, 40), F(80, 13)), ((2, 855), F(180, 13))):
        record = next(c for c in covers if (c['l'], c['a']) == source)
        row = record['returns'][0]
        level, offset = source
        for start, word in zip((value, 8**level*value-offset), row['word']):
            n = 14*start-5
            first = n
            for exponent in word:
                arg = 3*n+5
                require(v2(arg.numerator)-v2(arg.denominator) == exponent,
                        'rational control exact physical exponent')
                n = arg/2**exponent
            require(n == first, 'rational control closes and is preserved')
    require(F(243*6+80, 256) > 6, 'unguarded descent fails outside recurrent domain')
    for word, expected in (((2,), (1, 2)), ((1, 1, 3), (5, 6)),
                           ((1, 1, 1, 1, 4), (13, 14)), ((1, 1, 1, 4), (47, 14))):
        denominator = 2**sum(word)-3**len(word)
        numerator = clock = 0
        for exponent in word:
            numerator = 3*numerator+2**clock
            clock += exponent
        x = F(numerator, denominator)
        first = x
        values = []
        for exponent in word:
            values.append(x)
            arg = 3*x+1
            require(v2(arg.numerator)-v2(arg.denominator) == exponent,
                    'literal control exact exponent')
            x = arg/2**exponent
        require(x == first, 'literal control closure')
        q = first.denominator
        require(all(v.denominator == q for v in values), 'common control denominator')
        require((q, reduce(gcd, (v.numerator+q for v in values))) == expected,
                'preserve shifted gcd controls')
    for values, word, multiplier, offset in (
        ((5, 7), (1, 2), 3, -1),
        ((13, 33, 83), (1, 1, 5), 5, 1),
        ((23, 37, 29), (1, 2, 2), 3, 5),
        ((217, 355, 281, 451, 353, 559), (1, 2, 1, 2, 1, 3), 3, 59),
    ):
        require(all(multiplier*u+offset == 2**e*values[(i+1) % len(values)]
                    for i, (u, e) in enumerate(zip(values, word))),
                'sign, multiplier and offset-clearing controls close')
    path = (169, 32, 48, 72, 108, 162, 243)
    for u, nxt, exponent in zip(path, path[1:], (4, 1, 1, 1, 1, 1)):
        require(3*(14*u-5)+5 == 2**exponent*(14*nxt-5), 'nonclosed ordinary prefix')
    require(path[-1] != path[0] and v2(3*(14*path[-1]-5)+5) % 3 != 1,
            'prefix is not a cycle and its next row rejects')
    source_low, source_high = 873, 8**4*873
    for low_e, high_e in zip((4, 1, 1, 7, 4), (1, 1, 1, 1, 1)):
        next_values = []
        for value, exponent in ((source_low, low_e), (source_high, high_e)):
            arg = 3*(14*value-5)+5
            require(v2(arg) == exponent, 'ordinary level-four boundary witness')
            next_values.append((arg//2**exponent+5)//14)
        source_low, source_high = next_values
    require(source_low == 2 and source_high == 8**8*2-6400640,
            'boundary witness is in the proved source image')
    require(v2(21*source_low-5) == v2(21*source_high-5) == 0,
            'one simultaneous exponent-one row')
    require(3*source_high//2 == 8**8*3-9600960,
            'the pointwise witness leaves the boundary at the same level')
    require(2**8*2 == 512 and 2**8*3 == 768,
            'pointwise rank increases before any re-entry')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    asset = json.loads((HERE/'assets'/'covers.json').read_text())
    require((asset['delta'], asset['d']) == (3, 5), 'specified cell')
    require({tuple(x) for x in asset['internal']} == INTERNAL
            and {tuple(x) for x in asset['boundary']} == BOUNDARY, 'exact finite component')
    covers = asset['covers']
    require(len(covers) == 15 and {(c['l'], c['a']) for c in covers}
            == INTERNAL | RATIONAL_CONTROL_STATES | {(4, 0)}, 'exact complete cover set')
    sizes = [replay_cover(record) for record in covers]
    require(sum(n for n, _ in sizes) == 644, 'all covering cylinders replayed')
    bridge = next(c for c in covers if (c['l'], c['a']) == (7, 771840))
    require(len(bridge['transitions']) == 1, 'unique intermediate exit')
    row = bridge['transitions'][0]
    require((row['residue'], row['bits'], tuple(row['target']))
            == (9, 4, (8, 6400640)), 'second source guard')
    require(F(3, 16)*F(81, 8192) == F(243, 131072)
            and F(3, 16)*F(3015, 8192)+F(5, 16) == F(50005, 131072)
            and 81*873+3015 == 9*8192 and gcd(81, 16) == 1,
            'exact composite source map and congruence')
    probes = json.loads((HERE/'assets'/'tested_boundary_returns.json').read_text())
    require({tuple(p['source']) for p in probes} == BOUNDARY, 'both tested boundary sources')
    count = 0
    for probe in probes:
        level, offset = probe['source']
        for row in probe['returns']:
            target = tuple(row['target'])
            require(target in INTERNAL | BOUNDARY, 'tested return re-enters component')
            slope, intercept = target_map(level, offset, row, target)
            guarded_rank(level, offset, row, target, slope, intercept)
            count += 1
    require(count == 24, '24 separate boundary return tests, without completeness')
    controls(covers)
    print(f'644 covering cylinders; {sum(n for _, n in sizes)} internal rank edges; '
          '24 nonexhaustive boundary returns; exact closed and nonclosed controls.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
