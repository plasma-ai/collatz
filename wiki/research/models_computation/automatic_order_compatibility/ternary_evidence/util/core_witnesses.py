"""Replay retained finite integer witnesses without rerunning discovery."""
import json
from itertools import product
from .core_arithmetic import block, iterate, valuation_core, features

def ternary(n):
    digits = []
    while n:
        n, d = divmod(n, 3)
        digits.append(d)
    return digits[::-1]

def phase(n):
    ds = ternary(n)
    return (len(ds) % 2, ds.count(2) % 2, sum((a == 1 and b == 2 for a, b in zip(ds, ds[1:]))) % 2)

def core_signature(n, centres):
    return [valuation_core(a * n + c)[0] for a, c in centres]

def colour(n, centres):
    return [n % 8] + [phase(valuation_core(a * n + c)[1]) for a, c in centres]

def subword_system(depth):
    words = [()] + [w for k in range(1, depth + 1) for w in product((0, 1, 2), repeat=k)]
    index = {w: i for i, w in enumerate(words)}
    updates = {d: [(i, index[w[:-1]]) for i, w in reversed(list(enumerate(words))) if w and w[-1] == d] for d in range(3)}

    def counts(n):
        answer = [1] + [0] * (len(words) - 1)
        for d in ternary(n):
            for i, j in updates[d]:
                answer[i] += answer[j]
        return answer[1:]
    return (words[1:], counts)

def verify_report(report):
    """Replay the literal stored inputs, independently of the search seed."""
    centres = [tuple(x) for x in report['centres']]
    parse = lambda word: tuple((int(d == 'O') for d in word))
    row = report['modular_witness']
    n, y = (row['n'], row['y'])
    if not iterate(n, parse(row['word'])) == y:
        raise ValueError("Failed exact obligation: iterate(n, parse(row['word'])) == y")
    if not (row['A'], row['B'], row['C']) == block(parse(row['word'])):
        raise ValueError("Failed exact obligation: (row['A'], row['B'], row['C']) == block(parse(row['word']))")
    if not (n % 8 == y % 8 and n < y):
        raise ValueError('Failed exact obligation: n % 8 == y % 8 and n < y')
    if not core_signature(n, centres) == core_signature(y, centres) == row['valuations']:
        raise ValueError("Failed exact obligation: core_signature(n, centres) == core_signature(y, centres) == row['valuations']")
    if not features(n, centres) == row['features_before']:
        raise ValueError("Failed exact obligation: features(n, centres) == row['features_before']")
    if not features(y, centres) == row['features_after']:
        raise ValueError("Failed exact obligation: features(y, centres) == row['features_after']")
    if not all((a <= b for a, b in zip(row['features_before'], row['features_after']))):
        raise ValueError("Failed exact obligation: all((a <= b for a, b in zip(row['features_before'], row['features_after'])))")
    row = report['finite_phase_witness']
    values = [row['initial']]
    for _ in range(row['checked_blocks']):
        y = iterate(values[-1], parse(row['word']))
        if not (y is not None and y > values[-1]):
            raise ValueError('Failed exact obligation: y is not None and y > values[-1]')
        if not core_signature(y, centres) == core_signature(values[0], centres):
            raise ValueError('Failed exact obligation: core_signature(y, centres) == core_signature(values[0], centres)')
        values.append(y)
    i, j = row['collision']
    if not (values[i] == row['from'] and values[j] == row['to']):
        raise ValueError("Failed exact obligation: values[i] == row['from'] and values[j] == row['to']")
    shared = colour(values[i], centres)
    if not shared == colour(values[j], centres):
        raise ValueError('Failed exact obligation: shared == colour(values[j], centres)')
    if not json.loads(json.dumps(shared)) == json.loads(json.dumps(row['shared_colour'])):
        raise ValueError("Failed exact obligation: json.loads(json.dumps(shared)) == json.loads(json.dumps(row['shared_colour']))")
    row = report['noncommutative_subword_witness']
    n, y = (row['n'], row['y'])
    word = parse(row['word'])
    if not ''.join(('EOO' if d == 'Q' else 'O' for d in row['macro_word'])) == row['word']:
        raise ValueError("Failed exact obligation: ''.join(('EOO' if d == 'Q' else 'O' for d in row['macro_word'])) == row['word']")
    if not (iterate(n, word) == y and y > n and (n % 8 == y % 8)):
        raise ValueError('Failed exact obligation: iterate(n, word) == y and y > n and (n % 8 == y % 8)')
    if not block(word) == (row['A'], row['B'], row['C']):
        raise ValueError("Failed exact obligation: block(word) == (row['A'], row['B'], row['C'])")
    if not core_signature(n, centres) == core_signature(y, centres) == row['valuations']:
        raise ValueError("Failed exact obligation: core_signature(n, centres) == core_signature(y, centres) == row['valuations']")
    if not all((a <= b for a, b in zip(features(n, centres), features(y, centres)))):
        raise ValueError('Failed exact obligation: all((a <= b for a, b in zip(features(n, centres), features(y, centres))))')
    patterns, counts = subword_system(4)
    if not len(patterns) == row['patterns']:
        raise ValueError("Failed exact obligation: len(patterns) == row['patterns']")
    margins, lengths = ([], [])
    for p, c in centres:
        u, v = (valuation_core(p * n + c)[1], valuation_core(p * y + c)[1])
        margins.append(min((b - a for a, b in zip(counts(u), counts(v)))))
        lengths.append([len(ternary(u)), len(ternary(v))])
    if not (min(margins) >= 0 and margins == row['minimum_count_differences']):
        raise ValueError("Failed exact obligation: min(margins) >= 0 and margins == row['minimum_count_differences']")
    if not lengths == row['core_lengths']:
        raise ValueError("Failed exact obligation: lengths == row['core_lengths']")
    for row in report['two_block_cross_payments']:
        if not iterate(row['n'], parse(row['word'])) == row['y']:
            raise ValueError("Failed exact obligation: iterate(row['n'], parse(row['word'])) == row['y']")
        before = [valuation_core(row['n'] + c)[1] for c in (1, 10)]
        after = [valuation_core(row['y'] + c)[1] for c in (1, 10)]
        if not (before == row['before'] and after == row['after']):
            raise ValueError("Failed exact obligation: before == row['before'] and after == row['after']")
        if not [a - b for a, b in zip(before, after)] == row['difference']:
            raise ValueError("Failed exact obligation: [a - b for a, b in zip(before, after)] == row['difference']")
    for row in report['calibrations']:
        a, b, c = block(parse(row['word']))
        if not (a, b, c) == (row['A'], row['B'], row['C']):
            raise ValueError("Failed exact obligation: (a, b, c) == (row['A'], row['B'], row['C'])")
        n, y = (row['n'], row['end'])
        if not iterate(n, parse(row['word'])) == y:
            raise ValueError("Failed exact obligation: iterate(n, parse(row['word'])) == y")
        u = valuation_core(abs((a - b) * n + c))[1]
        v = valuation_core(abs((a - b) * y + c))[1]
        if not (u == b * v and u == row['displacement_core_before'] and (v == row['displacement_core_after'])):
            raise ValueError("Failed exact obligation: u == b * v and u == row['displacement_core_before'] and (v == row['displacement_core_after'])")
    for row in report['controls']:
        q, c, cycle = (row['q'], row['offset'], row['cycle'])
        for i, n in enumerate(cycle):
            if not ((q * n + c) // 2 if n % 2 else n // 2) == cycle[(i + 1) % len(cycle)]:
                raise ValueError('Failed exact obligation: ((q * n + c) // 2 if n % 2 else n // 2) == cycle[(i + 1) % len(cycle)]')
        a, b, carry = block(tuple((n % 2 for n in cycle)), q, c)
        if not (a, b, carry) == (row['A'], row['B'], row['C']):
            raise ValueError("Failed exact obligation: (a, b, carry) == (row['A'], row['B'], row['C'])")
        if not (a - b) * cycle[0] + carry == 0:
            raise ValueError('Failed exact obligation: (a - b) * cycle[0] + carry == 0')
