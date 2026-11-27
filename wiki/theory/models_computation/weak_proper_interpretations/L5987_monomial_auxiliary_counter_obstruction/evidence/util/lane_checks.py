"""Exact interfaces for synchronizing auxiliary pairs, not a full rate audit."""
from itertools import product
import json
from pathlib import Path
import random
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)
DATA = ROOT / 'wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/assets/necessary_formula.json'

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def auxiliary_kind(row1, row2):
    """A reset, identity pair, swapping pair, or unsupported comparison."""
    if bool(row1 & 1) != bool(row2 & 1):
        return None
    s, t = (row1 & 6, row2 & 6)
    if s == t:
        return 'reset'
    if (s, t) == (2, 4):
        return 'identity'
    if (s, t) == (4, 2):
        return 'swap'
    return None

def eligible(profile):
    kinds = [auxiliary_kind(profile[b][1], profile[b][2]) for b in (0, 1)]
    if None in kinds or kinds == ['identity', 'identity']:
        return False
    if profile[1][0] != 6 or not all((r & 1 and r & 6 for r in profile[1][1:])):
        return False
    return True

def permutation_kinds(profile):
    if profile[0][0] != 1 or profile[1][0] not in (3, 5, 6, 7):
        return None
    kinds = []
    for b in (0, 1):
        s, t = (profile[b][1] & 6, profile[b][2] & 6)
        if (s, t) == (2, 4):
            kinds.append('identity')
        elif (s, t) == (4, 2):
            kinds.append('swap')
        else:
            return None
    return None if kinds == ['identity', 'identity'] else kinds

def apply(profile, weights, x, bit, floor):
    out = []
    for i, mask in enumerate(profile[bit]):
        values = [x[j] + weights[bit][i][j] for j in range(3) if mask >> j & 1]
        value = (min if (bit, i) == (1, 0) else max)(values)
        out.append(max(0, value) if floor else value)
    return out

def main():
    profiles = json.loads(DATA.read_text())['profiles']
    selected = [i for i, p in enumerate(profiles) if eligible(p)]
    extended = []
    for idx, p in enumerate(profiles):
        kinds = [auxiliary_kind(p[b][1], p[b][2]) for b in (0, 1)]
        if None not in kinds and kinds != ['identity', 'identity'] and all((r & 6 for r in p[1][1:])):
            extended.append(dict(index=idx, profile=p, kinds=kinds))
    permutation_profiles = [dict(index=i, profile=p, kinds=permutation_kinds(p)) for i, p in enumerate(profiles) if permutation_kinds(p) is not None]
    require(256 in selected, 'target profile was not selected')
    rng = random.Random(9054)
    local_tests = reset_tests = path_tests = 0
    rows = []
    for idx in selected:
        profile = profiles[idx]
        kinds = [auxiliary_kind(profile[b][1], profile[b][2]) for b in (0, 1)]
        rows.append(dict(index=idx, profile=profile, kinds=kinds))
        for _ in range(50):
            weights = [[[rng.randint(-9, 9) for _ in range(3)] for _ in range(3)] for _ in (0, 1)]
            bound = max((abs(w) for mat in weights for row in mat for w in row))
            x = [rng.randint(-200, 200) for _ in range(3)]
            for floor in (False, True):
                start = [max(0, v) for v in x] if floor else x
                for b, kind in enumerate(kinds):
                    y = apply(profile, weights, start, b, floor)
                    delta = start[1] - start[2]
                    diff = y[1] - y[2]
                    if kind == 'reset':
                        require(abs(diff) <= 2 * bound, ('reset difference', idx, start, y))
                    else:
                        j = (profile[b][1] & 6).bit_length() - 1
                        k = (profile[b][2] & 6).bit_length() - 1
                        sign = 1 if kind == 'identity' else -1
                        cross = sign * delta + weights[b][1][j] - weights[b][2][k]
                        require(min(-2 * bound, cross) <= diff <= max(2 * bound, cross), ('clipping interval', idx, start, y, cross))
                    local_tests += 1
                y = apply(profile, weights, apply(profile, weights, start, 1, floor), 1, floor)
                require(max(y) - min(y) <= 3 * abs(start[1] - start[2]) + 8 * bound, ('two-one reset', idx, start, y))
                reset_tests += 1
        if all((kind != 'reset' for kind in kinds)):
            for floor in (False, True):
                weights = [[[rng.randint(-9, 9) for _ in range(3)] for _ in range(3)] for _ in (0, 1)]
                bound = max((abs(w) for mat in weights for row in mat for w in row))
                initial = [101, 37, 211]
                for word in product((0, 1), repeat=8):
                    x, sign, drift, max_abs = (initial[:], 1, 0, 0)
                    for b in word:
                        j = (profile[b][1] & 6).bit_length() - 1
                        k = (profile[b][2] & 6).bit_length() - 1
                        sign *= 1 if kinds[b] == 'identity' else -1
                        drift += sign * (weights[b][1][j] - weights[b][2][k])
                        max_abs = max(max_abs, abs(drift))
                        x = apply(profile, weights, x, b, floor)
                        require(abs(x[1] - x[2]) <= 2 * bound + abs(initial[1] - initial[2]) + 2 * max_abs, ('excursion bound', idx, word, x))
                        path_tests += 1
    order_tests = perturbed_order_tests = asymmetric_clip_tests = decoupling_tests = 0
    for row in permutation_profiles:
        profile, kinds = (row['profile'], row['kinds'])
        word = [1] if profile[1][0] == 6 else [1, 1] if kinds[1] == 'swap' else [1, 0, 1]
        row['order_word'] = word
        zeros = [[[0] * 3 for _ in range(3)] for _ in (0, 1)]
        for start in product((-10, 0, 10), repeat=3):
            for floor in (False, True):
                y = [max(0, v) for v in start] if floor else list(start)
                for b in word:
                    y = apply(profile, zeros, y, b, floor)
                require(y[0] <= min(y[1:]), ('order reset', row['index'], start, y))
                order_tests += 1
        for _ in range(100):
            weights = [[[rng.randint(-9, 9) for _ in range(3)] for _ in range(3)] for _ in (0, 1)]
            bound = max((abs(w) for mat in weights for r in mat for w in r))
            start = [rng.randint(-200, 200) for _ in range(3)]
            for floor in (False, True):
                x = [max(0, v) for v in start] if floor else start
                y = x[:]
                for b in word:
                    y = apply(profile, weights, y, b, floor)
                require(y[0] - min(y[1:]) <= 2 * len(word) * bound, ('weighted order reset', row['index'], x, y))
                perturbed_order_tests += 1
                for b, kind in enumerate(kinds):
                    y = apply(profile, weights, x, b, floor)
                    j = (profile[b][1] & 6).bit_length() - 1
                    k = (profile[b][2] & 6).bit_length() - 1
                    cross = (1 if kind == 'identity' else -1) * (x[1] - x[2]) + weights[b][1][j] - weights[b][2][k]
                    band = max(0, x[0] - min(x[1:])) + 4 * bound
                    require(min(-band, cross) <= y[1] - y[2] <= max(band, cross), ('asymmetric clipping', row['index'], x, y, cross, band))
                    asymmetric_clip_tests += 1
                    if min(x[1:]) - x[0] > 4 * bound:
                        require(y[1] == x[j] + weights[b][1][j] and y[2] == x[k] + weights[b][2][k], ('high-lane decoupling', row['index'], x, y))
                        if profile[1][0] & 1 or b == 0:
                            val = x[0] + weights[b][0][0]
                            require(y[0] == (max(0, val) if floor else val), ('low readout decoupling', row['index'], x, y))
                        decoupling_tests += 1
    result = dict(selected_profiles=rows, profile_count=len(rows), extended_profiles=extended, extended_count=len(extended), permutation_profiles=permutation_profiles, permutation_count=len(permutation_profiles), local_tests=local_tests, two_one_tests=reset_tests, path_prefix_tests=path_tests, order_tests=order_tests, perturbed_order_tests=perturbed_order_tests, asymmetric_clip_tests=asymmetric_clip_tests, decoupling_tests=decoupling_tests, scope='Exact finite tests of the clipping, order reset, and decoupling interfaces only; the rate proof is separate.')
    (OUTPUT / 'lane_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('selected_profiles', 'extended_profiles', 'permutation_profiles')}))
if __name__ == '__main__':
    main()
