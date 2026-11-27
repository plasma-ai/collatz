"""Test a fixed closed-convex-transport class against retained targets.

This reuses the 50 known p-cancelling words, not a new fixed-slice census.
Small ordinary controls are checked at their own source counts.
"""
import json
from math import gcd

from quotient_recovery import cycle, require, comps, rots
from band_seeds import band
from convex_transport import test_target


def test(name, w, m, b, targets):
    xs = cycle(w, m, b)
    q = xs[0].denominator
    good, lower, positive, safe, nonguarded, negative, singular = [], [], [], [], [], [], []
    for v in sorted(set(targets)):
        if v in rots(w):
            continue
        ys = cycle(v, m, b)
        if min(ys) <= 0 or max(ys) >= max(xs):
            continue
        r = test_target(w, v, m, b)
        lower.append(v)
        if 'weights' not in r:
            singular.append(r)
        elif r['positive']:
            positive.append(v)
            if r['denominator_D_gcd'] == 1:
                safe.append(r)
            else:
                nonguarded.append(r)
            if q % ys[0].denominator == 0:
                good.append(r)
        else:
            negative.append(r)
    return {'name': name, 'source': w, 'source_q': q, 'source_max': str(max(xs)),
            'lower_words': len(lower), 'convex_words': len(positive),
            'native_convex': good, 'coefficient_guarded': safe,
            'convex_guard_failures': nonguarded,
            'nonconvex_count': len(negative),
            'nonconvex_example': negative[:1], 'singular': singular}


def main():
    w = (1,) * 12 + (2, 3, 7)
    # Repeating each of the 35 anchored (5,8) words yields all 35 repeated
    # p-cancellers. The retained primitive class has 15 rotations.
    primitive = tuple(map(int, '111112121251113'))
    require(len(primitive) == 15 and sum(primitive) == 24, 'retained primitive input')
    targets = [u * 3 for u in comps(8, 5)] + rots(primitive)
    require(len(set(targets)) == 50, 'exact retained target set')
    require(all(cycle(v)[0].denominator == 13 for v in targets), 'p removed')
    first_band, _ = band(w, 3, 1)
    out = [test('retained', w, 3, 1, targets),
           test('retained_first_band', first_band, 3, 1, targets)]
    require(out[0]['lower_words'] == 50 and out[0]['nonconvex_count'] == 50
            and not out[0]['singular'], 'all retained p-free targets fail this convex class')
    require(out[1]['lower_words'] == 5 and out[1]['nonconvex_count'] == 5
            and not out[1]['singular'], 'first-band convex obstruction')
    for name, w, m, b in [
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('five1', (1, 4), 5, 1),
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
        ('offset281', (5, 1, 2, 3), 3, 281),
    ]:
        out.append(test(name, w, m, b, comps(sum(w), len(w))))
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
