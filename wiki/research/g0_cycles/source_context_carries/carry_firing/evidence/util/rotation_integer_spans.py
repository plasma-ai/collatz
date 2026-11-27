"""Exact signed extrapolation of pairs of genuine source-rotation profiles.

All relative dyadic shifts and all integer coefficients a>=2 are covered.
The coefficient solver uses two-adic elimination, or a legal-height bound
when its active affine charge forms are proportional. Author evidence only.
"""
from pathlib import Path
from collections import Counter
import json
from stable_carries import source, require

from locations import ASSETS, OUTPUT as HERE
def val2(n):
    require(n != 0, 'finite valuation input')
    n = abs(n)
    return (n & -n).bit_length() - 1


def power_height(n):
    if n <= 0 or n & (n - 1):
        return None
    return n.bit_length() - 1


def ceil_log_ratio(num, den):
    require(num > 0 and den > 0, 'positive ratio')
    ans = max(0, num.bit_length() - den.bit_length())
    while den << ans < num:
        ans += 1
    return ans


def charge(word, z, g):
    return [(1 << e) * z[(i + 1) % len(word)] - g * z[i]
            for i, e in enumerate(word)]


def coefficients(word, aa, bb, c):
    """All a>=2 permitting native powers and legal heights; supersets allowed."""
    k = len(word)
    active = [i for i in range(k) if aa[i]]
    if not active:
        return set(), 'identical'
    fixed = {}
    for i in range(k):
        if aa[i]:
            continue
        if bb[i] % c:
            return set(), 'constant_admission'
        h = power_height(bb[i] // c)
        if h is None:
            return set(), 'constant_not_power'
        fixed[i] = h
    i = active[0]
    found = None
    for j in active[1:]:
        determinant = aa[j] * bb[i] - aa[i] * bb[j]
        if determinant:
            found = (j, determinant)
            break
    candidates = set()
    if found:
        j, determinant = found
        v = val2(determinant)
        # c is odd. At least one term in the eliminated power equation
        # has valuation no greater than v.
        for r, other in ((i, j), (j, i)):
            bound = v - val2(aa[other])
            for h in range(bound + 1):
                numerator = (c << h) - bb[r]
                if numerator % aa[r] == 0:
                    a = numerator // aa[r]
                    if a >= 2:
                        candidates.add(a)
        return candidates, 'valuation'
    # All active affine forms are proportional. Their power ratios must
    # be positive dyadic powers. A proper support has a downward height
    # transition to a fixed-height row, giving a finite reference bound.
    odd = aa[i] >> val2(aa[i])
    delta = {}
    for j in active:
        if aa[j] >> val2(aa[j]) != odd:
            return set(), 'nondyadic_ratio'
        delta[j] = val2(aa[j]) - val2(aa[i])
    if len(active) == k:
        return set(), 'scalar_target'
    bounds = [word[j] + fixed[(j + 1) % k] - delta[j] - 1
              for j in active if (j + 1) % k in fixed]
    require(bounds, 'proper cyclic support has an exit')
    for h in range(min(bounds) + 1):
        numerator = (c << h) - bb[i]
        if numerator % aa[i] == 0:
            a = numerator // aa[i]
            if a >= 2:
                candidates.add(a)
    return candidates, 'height_exit'


def rotations(word, xs, c, g):
    k = len(word)
    rows = []
    seen = {}
    for r in range(k):
        hs = [sum(word[(i + j) % k] for j in range(r)) for i in range(k)]
        lo = min(hs)
        hs = [h - lo for h in hs]
        zs = [(1 << h) * xs[(i + r) % k] for i, h in enumerate(hs)]
        require(charge(word, zs, g) == [c << h for h in hs], 'rotation charge')
        key = tuple(hs)
        if key in seen:
            require(seen[key] == zs, 'equal charges have equal potential')
            continue
        seen[key] = zs
        rows.append({'rotation': r, 'height': hs, 'z': zs})
    return rows


def inspect(word, c, g, z):
    if min(z) <= 0:
        return None, 'nonpositive_state'
    cs = charge(word, z, g)
    hs = []
    for value in cs:
        if value % c:
            return None, 'native_admission'
        h = power_height(value // c)
        if h is None:
            return None, 'not_power'
        hs.append(h)
    target = [e + hs[(i + 1) % len(word)] - hs[i] for i, e in enumerate(word)]
    if min(target) < 1:
        return None, 'illegal_height'
    require(all(v % (1 << h) == 0 for v, h in zip(z, hs)), 'dyadic cycle integrality')
    ys = [v >> h for v, h in zip(z, hs)]
    require(all(y % 2 for y in ys), 'native odd target')
    for i, e in enumerate(target):
        require((1 << e) * ys[(i + 1) % len(word)] == g * ys[i] + c, 'target row')
    return {'height': hs, 'target_word': target, 'target_states': ys,
            'minimum': min(ys), 'maximum': max(ys)}, 'legal'


def test(name, word, g=3):
    determinant, rational = source(list(word), g)
    require(determinant > 0 and min(rational) > 0, 'positive source')
    phase = min(range(len(word)), key=rational.__getitem__)
    word = list(word[phase:]) + list(word[:phase])
    _, rational = source(word, g)
    c = rational[0].denominator
    require(c % 2 == 1, 'odd native conductor')
    require(all((c * x).denominator == 1 for x in rational), 'native source')
    xs = [int(c * x) for x in rational]
    profiles = rotations(word, xs, c, g)
    ratio_height = ceil_log_ratio(max(xs), min(xs))
    counts = Counter()
    successes = []
    legal_examples = []
    target_set = set()
    for j, left in enumerate(profiles):
        for right in profiles[j + 1:]:
            # Outside this bound one potential dominates by more than two,
            # and all its charge heights exceed the other's. A positive
            # integer extrapolation would require every unequal height gap
            # to equal the same binary repunit spacing. Distinct normalized
            # profiles have a varying gap, so no outside shift can work.
            span = max(abs(a - b) for a, b in zip(left['height'], right['height']))
            bound = span + ratio_height + 2
            for shift in range(-bound, bound + 1):
                az = [v << max(shift, 0) for v in left['z']]
                bz = [v << max(-shift, 0) for v in right['z']]
                low = [min(a, b) for a, b in zip(az, bz)]
                high = [max(a, b) for a, b in zip(az, bz)]
                difference = [b - a for a, b in zip(low, high)]
                # The positive min/max cone must preserve the input minimum.
                for base in (low, high):
                    bs = charge(word, base, g)
                    require(min(bs) > 0, 'envelope positive charge')
                    require(all(c * z >= min(xs) * v for z, v in zip(base, bs)), 'minimum cone')
                for direction in (1, -1):
                    step = [direction * d for d in difference]
                    base = low if direction == 1 else high
                    aa = charge(word, step, g)
                    bb = charge(word, base, g)
                    candidates, reason = coefficients(word, aa, bb, c)
                    counts['families'] += 1
                    counts['solver_' + reason] += 1
                    counts['coefficient_candidates'] += len(candidates)
                    for a in sorted(candidates):
                        z = [v + a * s for v, s in zip(base, step)]
                        target, verdict = inspect(word, c, g, z)
                        counts[verdict] += 1
                        if target is None:
                            continue
                        target_set.add(tuple(target['target_states']))
                        example = {'rotations': [left['rotation'], right['rotation']],
                                   'relative_shift': shift, 'direction': direction,
                                   'coefficient': a, **target}
                        if len(legal_examples) < 3:
                            legal_examples.append(example)
                        if target['minimum'] < min(xs):
                            successes.append(example)
                            counts['strict_minimum'] += 1
    return {'name': name, 'multiplier': g, 'word': word, 'K': len(word),
            'forcing': c, 'source_minimum': min(xs), 'source_maximum': max(xs),
            'rotation_profiles': len(profiles), 'counts': dict(counts),
            'distinct_legal_targets': len(target_set), 'legal_examples': legal_examples,
            'successes': successes}


def main():
    previous = json.loads((HERE / 'stable_carries.json').read_text())
    fixtures = [(r['name'], r['word'], 3) for r in previous if r['K'] <= 40]
    fixtures.extend([('five13', [1, 1, 5], 5), ('five17', [1, 3, 3], 5)])
    result = []
    for args in fixtures:
        row = test(*args)
        result.append(row)
        print(json.dumps({k: v for k, v in row.items() if k not in ('word', 'legal_examples', 'successes')}), flush=True)
        (HERE / 'rotation_integer_spans.json').write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
