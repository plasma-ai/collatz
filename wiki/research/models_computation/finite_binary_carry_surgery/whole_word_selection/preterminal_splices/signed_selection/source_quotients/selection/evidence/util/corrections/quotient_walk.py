"""Source half-quotient seeds, literal scheduling and complete capped basins."""
from .word_arithmetic import *
from pathlib import Path
import json

def step(y, m, d):
    return (m * y + d) // 2 if y % 2 else y // 2

def walk(xs, m, d, i, y, prefer_insert=False):
    p = len(xs)
    M = max(xs)
    terminal = {1} if d == -1 else {1, 2, 3} if m == 5 else {d, 2 * d}
    if m == 5:
        terminal = {1, 3, 8, 4, 2}
    start = (i, y)
    if not 0 < y < M or y in terminal:
        return {'initial': start, 'outcome': 'initial excluded'}
    seen = {}
    path = []
    total_source = 0
    while (i, y) not in seen:
        seen[i, y] = (len(path), total_source)
        e = xs[i] % 2
        retained = None
        insert = None
        if y % 2 == e:
            z = step(y, m, d)
            if 0 < z < M and z not in terminal:
                retained = ((i + 1) % p, z, [y], str(e), 's')
        z = step(y, m, d)
        if z % 2 == 1:
            z2 = step(z, m, d)
            if all((0 < t < M and t not in terminal for t in (z, z2))):
                insert = (i, z2, [y, z], str(y % 2) + '1', 'i')
        selected = insert or retained if prefer_insert else retained or insert
        if selected is None:
            if y % 2 != e and z % 2 == 0:
                cause = 'parity dead end'
            else:
                cause = 'height or terminal'
            return {'initial': start, 'outcome': cause, 'dead': (i, y), 'path': path}
        ii, yy, labels, word, kind = selected
        path.append({'state': (i, y), 'labels': labels, 'word': word, 'kind': kind})
        total_source += kind == 's'
        i, y = (ii, yy)
    q, s = seen[i, y]
    cycle = path[q:]
    source_count = total_source - s
    emitted = ''.join((t['word'] for t in cycle))
    labels = [a for t in cycle for a in t['labels']]
    if not len(labels) == len(emitted):
        raise RuntimeError('len(labels) == len(emitted)')
    if not all((step(a, m, d) == b for a, b in zip(labels, labels[1:] + labels[:1]))):
        raise RuntimeError('all((step(a, m, d) == b for a, b in zip(labels, labels[1:] + labels[:1])))')
    if not all((a % 2 == int(b) for a, b in zip(labels, emitted))):
        raise RuntimeError('all((a % 2 == int(b) for a, b in zip(labels, emitted)))')
    if not max(labels) < M:
        raise RuntimeError('max(labels) < M')
    return {'initial': start, 'outcome': 'accepted' if source_count else 'insertion-only', 'source_letters': source_count, 'word': emitted, 'labels': labels, 'prefix': path[:q], 'max': max(labels)}

def run():
    sources = [('d13', 3, 13, [int(x) for x in phases(w_('11010101'), 13)]), ('d235', 3, 235, [int(x) for x in phases(w_('11100'), 235)]), ('d233-high', 3, 233, [int(x) for x in phases(w_('0000111111101'), 233)]), ('d233-least', 3, 233, [int(x) for x in phases(w_('0101011011011'), 233)]), ('terminal', 3, 1, [1, 2]), ('minus5', 3, -1, [5, 7, 10]), ('minus17', 3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), ('five13', 5, 1, [13, 33, 83, 208, 104, 52, 26]), ('five17', 5, 1, [17, 43, 108, 54, 27, 68, 34])]
    rows = []
    for name, m, d, xs in sources:
        if not all((step(a, m, d) == b for a, b in zip(xs, xs[1:] + xs[:1]))):
            raise RuntimeError('all((step(a, m, d) == b for a, b in zip(xs, xs[1:] + xs[:1])))')
        trials = []
        for i, x in enumerate(xs):
            for sign in (-1, 1):
                y = (x + sign * d * (x % 2)) // 2
                if not 2 * y == x + sign * d * (x % 2):
                    raise RuntimeError('2 * y == x + sign * d * (x % 2)')
                for priority in (False, True):
                    trials.append({'cut': i, 'sign': sign, 'insert_first': priority, **walk(xs, m, d, i, y, priority)})
        counts = {s: sum((t['outcome'] == s for t in trials)) for s in sorted({t['outcome'] for t in trials})}
        accepted = [t for t in trials if t['outcome'] == 'accepted']
        basins = []
        for y in sorted({t['initial'][1] for t in trials}):
            seen = {}
            path = []
            z = y
            while 0 < z < max(xs) and z not in seen:
                seen[z] = len(path)
                path.append(z)
                z = step(z, m, d)
            if z in seen:
                cycle = path[seen[z]:]
                basins.append({'seed': y, 'outcome': 'cycle', 'cycle': cycle, 'excess': 2 * sum((a % 2 for a in cycle)) - len(cycle), 'path': path})
            else:
                basins.append({'seed': y, 'outcome': 'exit', 'exit': z, 'path': path})
        rows.append({'source': name, 'xs': xs, 'm': m, 'd': d, 'counts': counts, 'accepted_maxima': sorted({t['max'] for t in accepted}), 'basins': basins, 'trials': trials})
        if name in ('d13', 'd235', 'd233-high', 'd233-least'):
            if not not accepted:
                raise RuntimeError('not accepted')
            if not all((b['outcome'] == 'exit' or b['excess'] < 0 for b in basins)):
                raise RuntimeError("all((b['outcome'] == 'exit' or b['excess'] < 0 for b in basins))")
        if name == 'd13':
            if not len(basins) == 13:
                raise RuntimeError('len(basins) == 13')
            if not all((set(b['cycle']) == {1, 8, 4, 2} if b['outcome'] == 'cycle' else b['exit'] == 986 for b in basins)):
                raise RuntimeError("all((set(b['cycle']) == {1, 8, 4, 2} if b['outcome'] == 'cycle' else b['exit'] == 986 for b in basins))")
        if name == 'd235':
            if not len(basins) == 8:
                raise RuntimeError('len(basins) == 8')
            if not all((set(b['cycle']) == {188, 94, 47} if b['outcome'] == 'cycle' else b['exit'] in (3572, 4841) for b in basins)):
                raise RuntimeError("all((set(b['cycle']) == {188, 94, 47} if b['outcome'] == 'cycle' else b['exit'] in (3572, 4841) for b in basins))")
    return rows
