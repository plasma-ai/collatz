"""Full cyclic remainder box and the failure of greedy remainder deletion."""
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import json
from bit_transport import trajectory

def coefficients(word, a=3):
    S, W = (0, [])
    for i, e in enumerate(word):
        W.append(a ** (len(word) - 1 - i) * (1 << S))
        S += e
    return (W, (1 << S) - a ** len(word))

def cycle(word, rem, a=3, c=1):
    W, D = coefficients(word, a)
    start = Fraction(sum((w * (c - r) for w, r in zip(W, rem))), D)
    values, n = ([], start)
    for e, r in zip(word, rem):
        values.append(n)
        n = (a * n + c - r) / (1 << e)
    if not n == start:
        raise AssertionError('Failed obligation: n == start')
    if start.denominator == 1:
        if not all((n.denominator == 1 and n.numerator % 2 for n in values)):
            raise AssertionError('Failed obligation: all((n.denominator == 1 and n.numerator % 2 for n in values))')
    return values

def inspect(name, word):
    bounds = [(1 << e) // 18 for e in word]
    if not all((b == ((1 << e) - 1) // 18 for b, e in zip(bounds, word))):
        raise AssertionError('Failed obligation: all((b == ((1 << e) - 1) // 18 for b, e in zip(bounds, word)))')
    count = prod((b + 1 for b in bounds))
    if not count < 100000:
        raise AssertionError('Failed obligation: count < 100000')
    positive, integral = (0, [])
    for t in product(*(range(b + 1) for b in bounds)):
        rem = [18 * k for k in t]
        values = cycle(word, rem)
        if values[0] <= 0:
            continue
        positive += 1
        if values[0].denominator == 1:
            if not all((n > 0 and n.numerator % 3 for n in values)):
                raise AssertionError('Failed obligation: all((n > 0 and n.numerator % 3 for n in values))')
            if not all((0 <= r < 1 << e for r, e in zip(rem, word))):
                raise AssertionError('Failed obligation: all((0 <= r < 1 << e for r, e in zip(rem, word)))')
            integral.append(dict(t=t, values=[int(n) for n in values]))
    return dict(name=name, word=word, box_size=count, positive=positive, integral=integral)

def endpoint_lifts(word, target):
    W, D = coefficients(word)
    K, E = (len(word), sum(word))
    bounds = [((1 << e) - 1) // 18 for e in word]
    lifts = []
    for t in product(*(range(b + 1) for b in bounds)):
        N = (target << E) - sum(W) + 18 * sum((w * k for w, k in zip(W, t)))
        if N <= 0 or N % 3 ** K:
            continue
        source = N // 3 ** K
        if source % 3 == 0:
            continue
        n, values = (source, [source])
        for e, k in zip(word, t):
            z = 3 * n + 1 - 18 * k
            if not z % (1 << e) == 0:
                raise AssertionError('Failed obligation: z % (1 << e) == 0')
            n = z >> e
            if not (n >= 5 and n % 2 and n % 3):
                raise AssertionError('Failed obligation: n >= 5 and n % 2 and n % 3')
            values.append(n)
        if not n == target:
            raise AssertionError('Failed obligation: n == target')
        lifts.append(dict(source=source, t=t, values=values))
    return dict(word=word, target=target, lifts=sorted(lifts, key=lambda r: r['source']))

def main():
    rows = [inspect('unit', [2]), inspect('1^4 2^6', [1] * 4 + [2] * 6), inspect('1114', [1, 1, 1, 4]), inspect('monotone_domination', [1, 2, 1, 1, 1, 1, 2, 2, 1, 2, 1, 1, 2, 1, 1, 1, 6]), inspect('one_long_row', [1] * 16 + [11])]
    if not rows[0]['integral'] == [dict(t=(0,), values=[1])]:
        raise AssertionError("Failed obligation: rows[0]['integral'] == [dict(t=(0,), values=[1])]")
    if not all((not row['integral'] for row in rows[1:])):
        raise AssertionError("Failed obligation: all((not row['integral'] for row in rows[1:]))")
    controls = []
    for a, c, start in [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 5, 19), (3, 5, 23), (3, 5, 187), (3, 59, 217)]:
        word, values, end = trajectory(a, c, start)
        if not end == start:
            raise AssertionError('Failed obligation: end == start')
        rem = [0] * len(word)
        reconstructed = cycle(word, rem, a, c)
        if not reconstructed == list(map(Fraction, values)):
            raise AssertionError('Failed obligation: reconstructed == list(map(Fraction, values))')
        controls.append(dict(a=a, c=c, start=start, word=word, values=values))
    v, e, r = ([1573, 295, 443, 41], [4, 1, 5], [0, 0, 18])
    if not all((3 * a + 1 == (b << f) + t for a, b, f, t in zip(v, v[1:], e, r))):
        raise AssertionError('Failed obligation: all((3 * a + 1 == (b << f) + t for a, b, f, t in zip(v, v[1:], e, r)))')
    if not all((n % 2 and n % 3 for n in v)):
        raise AssertionError('Failed obligation: all((n % 2 and n % 3 for n in v))')
    if not ((32 * 41 - 1) // 3 == 437 and (2 * 437 - 1) // 3 == 291 and (291 % 3 == 0)):
        raise AssertionError('Failed obligation: (32 * 41 - 1) // 3 == 437 and (2 * 437 - 1) // 3 == 291 and (291 % 3 == 0)')
    W, D = coefficients(e)
    literal_start = Fraction((1 << sum(e)) * v[-1] - sum(W), 3 ** len(e))
    if not literal_start == Fraction(4655, 3):
        raise AssertionError('Failed obligation: literal_start == Fraction(4655, 3)')
    backwards = [endpoint_lifts([4, 1, 5], 41), endpoint_lifts([1] * 16 + [11], 126113)]
    if not [r['source'] for r in backwards[0]['lifts']] == [1573]:
        raise AssertionError("Failed obligation: [r['source'] for r in backwards[0]['lifts']] == [1573]")
    if not [r['source'] for r in backwards[1]['lifts']] == [131071]:
        raise AssertionError("Failed obligation: [r['source'] for r in backwards[1]['lifts']] == [131071]")
    out = dict(boxes=rows, native_controls=controls, endpoint_lifts=backwards, greedy_counterexample=dict(values=v, word=e, remainders=r, literal_start=str(literal_start), dead_predecessor=291))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(dict(boxes=rows, controls=len(controls), endpoint_lifts=[dict(target=r['target'], sources=[x['source'] for x in r['lifts']]) for r in backwards], greedy_counterexample=out['greedy_counterexample']), indent=2))
if __name__ == '__main__':
    main()
