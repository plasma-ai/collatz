"""Exact first tests of recurrent transfer pumps; no orbit divergence inference."""
import json
from fractions import Fraction
from math import lcm
from pathlib import Path
import random
HERE = Path(__file__).resolve().parent
import sys
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / 'output'
OUTPUT.mkdir(parents=True, exist_ok=True)
ASSETS = ROOT / 'wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/assets'

def shortcut(n, a=3, c=1):
    return n // 2 if n % 2 == 0 else (a * n + c) // 2

def model_functions(model):
    qs = [Fraction(x) for x in model['initial']]
    qs += [Fraction(x) for digit in model['weights'] for row in digit for x in row]
    scale = lcm(*(x.denominator for x in qs))
    weights = [[[int(Fraction(x) * scale) for x in row] for row in digit] for digit in model['weights']]
    initial = tuple((int(Fraction(x) * scale) for x in model['initial']))
    supports = model['supports']

    def step(p, b):
        return tuple((max(0, (min if b == 1 and i == 0 else max)((p[j] + weights[b][i][j] for j in supports[b][i]))) for i in range(3)))

    def word(n, p=initial, leading=True):
        for b in bin(n)[2 if leading else 3:]:
            p = step(p, int(b))
        return p
    return (step, word, initial, scale)

def trailing(n):
    return ((n ^ n + 1) >> 1).bit_length()

def search_pump(state, bound, modulus=None):
    for v in range(1, bound):
        sv = state(v)
        c = v
        odds = 0
        for s in range(1, 49):
            odds += c & 1
            c = shortcut(c)
            if c <= 2:
                break
            if 3 ** odds <= 2 ** s:
                continue
            if state(c) == sv:
                return dict(v=v, c=c, steps=s, odds=odds, coefficient=3 ** odds, modulus=modulus)
    return None

def check_stats_pump(witness, modulus):
    v, c, s, a = (witness[k] for k in ('v', 'c', 'steps', 'coefficient'))
    odd_modulus = modulus
    while odd_modulus % 2 == 0:
        odd_modulus //= 2
    j = max(2, a.bit_length())
    while ((1 << j) - 1) % odd_modulus:
        j += 1
    high = (1 << j) - 1
    delta = (a * high).bit_length() - j - s
    if not delta >= 1:
        raise AssertionError('failed exact obligation')
    minimum_b = max(v.bit_length() + 1, s + c.bit_length() + 1, s + modulus.bit_length())
    for b in range(minimum_b, minimum_b + 20):
        n = (high << b) + v
        y = n
        for _ in range(s):
            y = shortcut(y)
        if not y == (a * high << b - s) + c:
            raise AssertionError('failed exact obligation')
        nxt = (high << b + delta) + v
        if not (y.bit_length(), y.bit_count(), trailing(y), y % modulus) == (nxt.bit_length(), nxt.bit_count(), trailing(nxt), nxt % modulus):
            raise AssertionError('failed exact obligation')
    return dict(**witness, high_ones=j, delta=delta, minimum_b=minimum_b, checked_b=20)

def main():
    output = {'models': [], 'stats': []}
    toy_checks = 0
    for length in range(21, 140):
        for ones in range(13, length-7):
            source = 64*((1 << (ones-5))-1)*(1 << (length-1-ones))+31
            target = source
            for _ in range(5):
                target = shortcut(target)
            if (source.bit_length(), source.bit_count(), target.bit_length(), target.bit_count()) != (length, ones, length+3, ones):
                raise AssertionError('popcount class pump')
            if target != 243*((1 << (ones-5))-1)*(1 << (length-ones))+242:
                raise AssertionError('five-step popcount identity')
            toy_checks += 1
            if ones <= length-9:
                source = 128*((1 << (ones-5))-1)*(1 << (length-2-ones))+62
                target = source
                for _ in range(6):
                    target = shortcut(target)
                if (source.bit_length(), source.bit_count(), trailing(source), target.bit_length(), target.bit_count(), trailing(target)) != (length, ones, 0, length+2, ones, 0):
                    raise AssertionError('popcount trailing-ones class pump')
                if target != 243*((1 << (ones-5))-1)*(1 << (length-ones-1))+242:
                    raise AssertionError('six-step popcount identity')
                toy_checks += 1
    output['class_pump_checks'] = toy_checks
    for model in json.loads((ASSETS / 'failed_models.json').read_text())[:2]:
        step, word, initial, scale = model_functions(model)
        q = initial
        for t in range(200000):
            nq = step(q, 0)
            if nq == q:
                break
            q = nq
        else:
            raise ValueError('no fixed zero state found')
        cache = {0: q}

        def state(n):
            if n not in cache:
                chain = []
                m = n
                while m not in cache:
                    chain.append(m)
                    m >>= 1
                for m in reversed(chain):
                    cache[m] = step(cache[m >> 1], m & 1)
            return cache[n]
        witness = search_pump(state, 1 << 16)
        expected = {'genuine_min': (22, 26, 3, 2),
                    'chain_fit_1': (27, 283, 30, 21)}
        if model['label'] not in expected or witness is None:
            raise AssertionError('missing named model pump')
        if tuple(witness[k] for k in ('v', 'c', 'steps', 'odds')) != expected[model['label']]:
            raise AssertionError('named model segment changed')
        record = {'label': model['label'], 'scale': scale, 'fixed_point': q, 'initial_reset_time': t, 'pump': witness}
        if witness:
            v, c, s, a = (witness[k] for k in ('v', 'c', 'steps', 'coefficient'))
            j = max(2, a.bit_length())
            high = (1 << j) - 1
            delta = (a * high).bit_length() - high.bit_length() - s
            reset_times = []
            for prefix in (high, a * high):
                p = word(prefix, initial, leading=False)
                for r in range(300000):
                    if p == q:
                        reset_times.append(r)
                        break
                    p = step(p, 0)
                else:
                    raise ValueError('prefix did not reach fixed point')
            minimum_b = max(reset_times[0] + v.bit_length(), s + reset_times[1] + c.bit_length(), s + c.bit_length(), v.bit_length())
            if not (delta > 0 and state(v) == state(c)):
                raise AssertionError('failed exact obligation')
            for extra in (0, 1, 7):
                b = minimum_b + extra
                n = (high << b) + v
                y = n
                for _ in range(s):
                    y = shortcut(y)
                if not y == (a * high << b - s) + c:
                    raise AssertionError('failed exact obligation')
                nxt = (high << b + delta) + v
                if not y.bit_length() == nxt.bit_length():
                    raise AssertionError('failed exact obligation')
                if not word(nxt, initial, leading=False) == word(y, initial, leading=False):
                    raise AssertionError('failed exact obligation')
            record.update(high_ones=j, delta=delta, prefix_reset_times=reset_times, minimum_b=minimum_b, checked_b=3)
            expected_reset = {'genuine_min': ((0, 0, 13814), 8, [38525, 38521], 38530, 1),
                              'chain_fit_1': ((0, 0, 0), 12, [217, 6], 222, 4)}
            if (q, scale, reset_times, minimum_b, delta) != expected_reset[model['label']]:
                raise AssertionError('named reset witness changed')
        output['models'].append(record)
        print(json.dumps(record), flush=True)
    for modulus in (1, 8, 64, 27, 1728):
        state = lambda n: (n.bit_count(), trailing(n), n % modulus)
        witness = search_pump(state, 1 << 16, modulus)
        expected_stats = {1: (9, 17, 4, 3), 8: (9, 17, 4, 3),
                          64: (71, 263, 14, 10), 27: (182, 668, 14, 10),
                          1728: (3311, 18863, 7, 6)}
        if witness is None or tuple(witness[k] for k in ('v', 'c', 'steps', 'odds')) != expected_stats[modulus]:
            raise AssertionError('missing named statistic pump')
        record = check_stats_pump(witness, modulus) if witness else {'modulus': modulus, 'found': False, 'limit': 1 << 16}
        output['stats'].append(record)
        print(json.dumps(record), flush=True)
    rng = random.Random(30917)
    examples = 0
    for d in range(1, 9):
        for _ in range(8):
            maps = []
            for b in (0, 1):
                rows = []
                for i in range(d):
                    support = [j for j in range(d) if rng.randrange(2)] or [rng.randrange(d)]
                    weights = [rng.randint(-5, -1) if b == 0 else rng.randint(-3, 2) for _ in support]
                    rows.append((bool(rng.randrange(2)), support, weights))
                maps.append(rows)

            def action(p, b):
                return tuple((max(0, (max if op else min)((p[j] + w for j, w in zip(support, weights)))) for op, support, weights in maps[b]))
            zero = (0,) * d
            initial = tuple((rng.randint(0, 100) for _ in range(d)))

            def encode(n, p, include_leading):
                for digit in bin(n)[2 if include_leading else 3:]:
                    p = action(p, int(digit))
                return p
            if not action(action(action(zero, 1), 0), 0) == zero:
                raise AssertionError('failed exact obligation')
            if not encode(9, zero, True) == encode(17, zero, True):
                raise AssertionError('failed exact obligation')
            high, b = (31, 300)
            x = (high << b) + 9
            y = x
            for _ in range(4):
                y = shortcut(y)
            nxt = (high << b + 1) + 9
            if not y.bit_length() == nxt.bit_length():
                raise AssertionError('failed exact obligation')
            if not encode(y, initial, False) == encode(nxt, initial, False):
                raise AssertionError('failed exact obligation')
            examples += 1
    output['uniform_reset_chamber'] = dict(dimensions=[1, 8], cases=examples, condition='all zero weights <= -eps; all one weights <= 2 eps; eps > 0', pump=[9, 14, 7, 11, 17], scope='finite tests of the written all-dimensional pump proof')
    print(json.dumps(output['uniform_reset_chamber']), flush=True)
    (OUTPUT / 'pump_checks.json').write_text(json.dumps(output, indent=2) + '\n')
if __name__ == '__main__':
    main()
