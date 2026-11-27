"""Complete real two-dimensional envelope spans, with native admission.

Normalize the smallest output height to zero. Legality bounds every height
by A-K. Choosing that row and an independent row determines both coefficients
exactly. No coefficient size bound or numerical solver is used.
"""
from pathlib import Path
from collections import Counter
from math import gcd
import json
from stable_carries import source, require
from rotation_integer_spans import rotations, charge, ceil_log_ratio, power_height

from locations import ASSETS, OUTPUT as HERE
def span(word, c, g, minimum, low, high):
    p, q = charge(word, low, g), charge(word, high, g)
    k, cap = len(word), sum(word) - len(word)
    counts = Counter()
    examples = []
    seen = set()
    for i in range(k):
        j = next((r for r in range(k) if p[i] * q[r] != p[r] * q[i]), None)
        if j is None:
            return {'rank_one': 1}, []
        det = p[i] * q[j] - p[j] * q[i]
        linear_a = [q[j] * u - p[j] * v for u, v in zip(p, q)]
        linear_b = [p[i] * v - q[i] * u for u, v in zip(p, q)]
        if det < 0:
            det = -det
            linear_a = [-v for v in linear_a]
            linear_b = [-v for v in linear_b]
        for h in range(cap + 1):
            counts['normalized_pivots'] += 1
            t = 1 << h
            hs = []
            for a, b in zip(linear_a, linear_b):
                value = a + t * b
                if value % det:
                    break
                height = power_height(value // det)
                if height is None or height > cap:
                    break
                hs.append(height)
            if len(hs) < k:
                continue
            signature = tuple(hs)
            if signature in seen:
                continue
            seen.add(signature)
            counts['power_profiles'] += 1
            target = [e + hs[(r + 1) % k] - hs[r] for r, e in enumerate(word)]
            if min(target) < 1:
                counts['illegal_height'] += 1
                continue
            signed_det = p[i] * q[j] - p[j] * q[i]
            an = c * (q[j] - t * q[i])
            bn = c * (t * p[i] - p[j])
            if signed_det < 0:
                an, bn = -an, -bn
            zs = [an * a + bn * b for a, b in zip(low, high)]
            require(min(zs) > 0, 'positive cyclic inverse')
            require(charge(word, zs, g) == [det * c * (1 << r) for r in hs], 'coefficient rows')
            counts['legal_rational'] += 1
            if not any(z < minimum * det * (1 << r) for z, r in zip(zs, hs)):
                counts['not_smaller'] += 1
                continue
            counts['strict_rational'] += 1
            if zs[0] % (det << hs[0]):
                counts['native_admission_failure'] += 1
                continue
            require(all(z % (det << r) == 0 for z, r in zip(zs, hs)), 'native closure')
            ys = [z // (det << r) for z, r in zip(zs, hs)]
            require(all(y % 2 for y in ys), 'native odd return')
            for r, e in enumerate(target):
                require((1 << e) * ys[(r + 1) % k] == g * ys[r] + c, 'literal native row')
            counts['strict_native'] += 1
            divisor = gcd(gcd(abs(an), abs(bn)), det)
            examples.append({'height': hs, 'target_word': target, 'target_states': ys,
                             'minimum': min(ys), 'maximum': max(ys),
                             'coefficient_numerators': [an // divisor, bn // divisor],
                             'coefficient_denominator': det // divisor})
    return dict(counts), examples


def test(name, word, g=3):
    _, rational = source(list(word), g)
    phase = min(range(len(word)), key=rational.__getitem__)
    word = list(word[phase:]) + list(word[:phase])
    determinant, rational = source(word, g)
    require(determinant > 0 and min(rational) > 0, 'positive source')
    c = rational[0].denominator
    xs = [int(c * x) for x in rational]
    profiles = rotations(word, xs, c, g)
    ratio_height = ceil_log_ratio(max(xs), min(xs))
    counts = Counter()
    successes = []
    unique_targets = set()
    for j, left in enumerate(profiles):
        for right in profiles[j + 1:]:
            base_span_done = False
            gap = max(abs(a - b) for a, b in zip(left['height'], right['height']))
            bound = gap + ratio_height + 2
            for shift in range(-bound, bound + 1):
                az = [z << max(shift, 0) for z in left['z']]
                bz = [z << max(-shift, 0) for z in right['z']]
                crosses = any(a > b for a, b in zip(az, bz)) and any(a < b for a, b in zip(az, bz))
                if not crosses:
                    if base_span_done:
                        continue
                    base_span_done = True
                    # Outside this shift interval there are no crossings;
                    # arbitrary real coefficients absorb the dyadic scale.
                low = [min(a, b) for a, b in zip(az, bz)]
                high = [max(a, b) for a, b in zip(az, bz)]
                tally, examples = span(word, c, g, min(xs), low, high)
                counts.update(tally)
                counts['spans'] += 1
                counts['crossing_spans' if crosses else 'original_spans'] += 1
                for example in examples:
                    key = tuple(example['target_states'])
                    unique_targets.add(key)
                    if len(successes) < 100:
                        successes.append({'rotations': [left['rotation'], right['rotation']],
                                          'relative_shift': shift, 'crosses': crosses, **example})
    return {'name': name, 'multiplier': g, 'word': word, 'K': len(word),
            'forcing': c, 'source_minimum': min(xs), 'source_maximum': max(xs),
            'height_cap': sum(word) - len(word), 'counts': dict(counts),
            'distinct_native_targets': len(unique_targets), 'successes': successes}


def main():
    previous = json.loads((HERE / 'stable_carries.json').read_text())
    fixtures = [(r['name'], r['word'], 3) for r in previous if r['K'] <= 40]
    fixtures.extend([('five13', [1, 1, 5], 5), ('five17', [1, 3, 3], 5)])
    result = []
    for args in fixtures:
        row = test(*args)
        result.append(row)
        print(json.dumps({k: v for k, v in row.items() if k not in ('word', 'successes')}), flush=True)
        (HERE / 'rotation_pair_spans.json').write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
