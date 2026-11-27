"""Exact moving-ceiling comparisons and native controls for the lane proof."""
import json
from pathlib import Path
import random
from lane_checks import apply, require
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)

def main():
    data = json.loads((OUTPUT / 'support_census.json').read_text())
    identity = [r for r in data['profiles'] if r['kind'] == 'reducible_auxiliary']
    require(len(identity) == 30, 'identity count')
    for row in identity:
        p = row['profile']
        require(p[0][0] == 1 and p[1][0] in (6, 7), 'identity readout')
        require(all((p[b][1] & 6 == 2 and p[b][2] & 6 == 4 for b in (0, 1))), 'identity base lanes')
    rng = random.Random(9056)
    comparisons = clip_tests = 0
    for row in identity:
        p = row['profile']
        for _ in range(100):
            weights = [[[rng.randint(-9, 9) for _ in range(3)] for _ in range(3)] for _ in (0, 1)]
            bound = max((abs(w) for mat in weights for r in mat for w in r))
            initial = [rng.randint(-100, 100) for _ in range(3)]
            word = [rng.randrange(2) for _ in range(64)]
            for floor in (False, True):
                x = [max(0, v) for v in initial] if floor else initial[:]
                y = [x[0], x[2]]
                z = x[1]
                ceiling = 0
                for b in word:
                    previous = x[:]
                    ar = [y[0] + weights[b][0][0]] if b == 0 else [y[1] + weights[b][0][2]]
                    if b == 1 and p[1][0] & 1:
                        ar.append(y[0] + weights[b][0][0])
                    cr = [y[1] + weights[b][2][2]]
                    if p[b][2] & 1:
                        cr.append(y[0] + weights[b][2][0])
                    ay = min(ar) if b else max(ar)
                    cy = max(cr)
                    y = [max(0, ay), max(0, cy)] if floor else [ay, cy]
                    if b == 1:
                        ceiling = max(ceiling, y[0] - z - weights[1][0][1])
                    z = z + weights[b][1][1]
                    if floor:
                        z = max(0, z)
                    x = apply(p, weights, x, b, floor)
                    require(x[1] >= z, ('base lower', row['index']))
                    require(y[0] - ceiling <= x[0] <= y[0] and y[1] - ceiling <= x[2] <= y[1], ('moving ceiling', row['index'], x, y, ceiling))
                    comparisons += 1
                    cross = previous[1] - previous[2] + weights[b][1][1] - weights[b][2][2]
                    band = max(0, previous[0] - min(previous[1:])) + 4 * bound
                    require(min(-band, cross) <= x[1] - x[2] <= max(band, cross), ('identity clip', row['index']))
                    clip_tests += 1
    covered = [r for r in data['profiles'] if r['kind'] in ('permutation', 'reducible_auxiliary')]
    require(len(covered) == 210, 'covered count')
    weights = [[[-1] * 3 for _ in range(3)] for _ in (0, 1)]
    controls = 0
    for row in covered:
        p = row['profile']
        cache = {1: [3, 3, 3]}

        def state(n):
            if n not in cache:
                cache[n] = apply(p, weights, state(n // 2), n % 2, True)
            return cache[n]

        def value(n):
            ans = n.bit_length() - 1 + state(n)[0]
            require(ans == max(3, n.bit_length() - 1), 'plateau realization')
            return ans
        for cycle in ([5, 7, 10], [1, 3, 8, 4, 2]):
            vals = [value(n) for n in cycle]
            require(len(set(vals)) == 1, 'bounded native cycle not retained')
            controls += 1
        require(value(15) < value(23), 'actual failure')
    result = dict(identity_profiles=[r['index'] for r in identity], moving_ceiling_comparisons=comparisons, identity_clipping_tests=clip_tests, covered_supports=210, native_cycle_checks=controls, scope='Exact local inequalities and finite native controls only, not a verification of the asymptotic theorem.')
    (OUTPUT / 'identity_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'identity_profiles'}))
if __name__ == '__main__':
    main()
