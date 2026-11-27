"""Check the signed repair, including its exact denominator-only limit."""
from pathlib import Path
import json
from boolean_invariants import machine
from floor_cycle import fast_machine
from boundary_test import data

def charge(e, state, p):
    lengths, offsets, E, pack, step = fast_machine(e)
    k = len(e)
    buffers = [state >> o & (1 << length) - 1 for o, length in zip(offsets, lengths)]
    h = [state >> E + i & 1 for i in range(k)]
    weights = []
    s = 0
    out = 0
    for i, v in enumerate(e):
        weight = 3 ** (k - 1 - i) * (1 << s) if p is None else pow(3, k - 1 - i, p) * pow(2, s, p) % p
        f = (buffers[i] & 1) + h[i]
        buffer = buffers[(i + 1) % k]
        tau = sum(((buffer >> d & 1) << v - 1 - d for d in range(v)))
        out += weight * (f - tau)
        s += v
    return out if p is None else out % p

def main():
    report = []
    for e, p in [((1, 1, 3), 5), ((1, 1, 1, 4), 47), ((1, 2, 1, 3), 47)]:
        n, initial, transition = machine(e)
        c, d = data(e)
        if not d % p == 0:
            raise AssertionError('Failed obligation: d % p == 0')
        values = [charge(e, s, p) for s in range(1 << n)]
        if not values[initial] == c * pow(2, -1, p) % p:
            raise AssertionError('Failed obligation: values[initial] == c * pow(2, -1, p) % p')
        if not (values[0] == 0 and values[initial] != 0):
            raise AssertionError('Failed obligation: values[0] == 0 and values[initial] != 0')
        if not all((values[t] == values[s] * pow(2, -1, p) % p for s, t in enumerate(transition))):
            raise AssertionError('Failed obligation: all((values[t] == values[s] * pow(2, -1, p) % p for s, t in enumerate(transition)))')
        integer_values = [charge(e, s, None) for s in range(1 << n)]
        if not integer_values[initial] == (c - d) // 2:
            raise AssertionError('Failed obligation: integer_values[initial] == (c - d) // 2')
        if not all((2 * integer_values[t] == integer_values[s] - d * (t & 1) for s, t in enumerate(transition))):
            raise AssertionError('Failed obligation: all((2 * integer_values[t] == integer_values[s] - d * (t & 1) for s, t in enumerate(transition)))')
        report.append(dict(word=e, p=p, states=1 << n, initial_charge=values[initial]))
    row = json.loads(Path(__file__).with_name('floor_cycle.json').read_text())
    e = row['word']
    p = 5
    lengths, offsets, E, pack, step = fast_machine(e)
    initial = int(row['initial'])
    dominating = int(row['dominating'])
    c, d = data(e)
    if not (d % p == 0 and c % p):
        raise AssertionError('Failed obligation: d % p == 0 and c % p')
    if not charge(e, initial, p) == c * pow(2, -1, p) % p != 0:
        raise AssertionError('Failed obligation: charge(e, initial, p) == c * pow(2, -1, p) % p != 0')
    if not charge(e, dominating, p) == 0:
        raise AssertionError('Failed obligation: charge(e, dominating, p) == 0')
    for state0 in [initial, dominating]:
        state = state0
        for _ in range(64):
            nxt = step(state)
            if not charge(e, nxt, p) == charge(e, state, p) * pow(2, -1, p) % p:
                raise AssertionError('Failed obligation: charge(e, nxt, p) == charge(e, state, p) * pow(2, -1, p) % p')
            state = nxt
    report.append(dict(word=e, p=p, initial_charge=charge(e, initial, p), dominating_charge=0))
    Path(__file__).with_suffix('.json').write_text(json.dumps(report, indent=2) + '\n')
    print(report)
if __name__ == '__main__':
    main()
