"""Test the stronger cap sign on full mod-9 paths, with exact source bounds.

For each (current value, exponent sum) the smallest starting source dominates
all others: later legal continuations and prefix caps are identical, while
nondecrease is easier for the smaller source. This is not a random sample.
"""
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import json
from closed_graph import edges

@lru_cache(None)
def successors(n):
    return edges(n)

def run(K, E, state_cap=2000000):
    D = (1 << E) - 3 ** K
    if not D > 0:
        raise AssertionError('Failed obligation: D > 0')
    Cbar = sum((3 ** (K - 1 - j) * (1 << (E * j + K - 1) // K) for j in range(K)))
    bound = Cbar // D
    states = {(n, 0): (n, None) for n in range(5, bound + 1, 2) if n % 3}
    peak, visited = (len(states), len(states))
    nonliteral = 0
    for j in range(1, K + 1):
        ceiling = (E * j + K - 1) // K
        nxt = {}
        for (n, s), (source, previous) in states.items():
            for m, e in successors(n):
                total = s + e
                if total > ceiling or total + (K - j) > E:
                    continue
                if 3 * n + 1 != m << e:
                    nonliteral += 1
                key = (m, total)
                if key not in nxt or source < nxt[key][0]:
                    nxt[key] = (source, (n, e, 3 * n + 1 - (m << e), previous))
        states = nxt
        peak = max(peak, len(states))
        visited += len(states)
        if not peak <= state_cap:
            raise AssertionError('state cap, not a completed test')
        if not states:
            break
    candidates = [(source, n, record) for (n, s), (source, record) in states.items() if s == E and n >= source]
    result = dict(K=K, E=E, source_bound=bound, exact_bound=str(Fraction(Cbar, D)), peak_states=peak, states_processed=visited, last_level=j, nonliteral_transitions=nonliteral, nondecreasing=bool(candidates))
    if candidates:
        source, n, record = min(candidates, key=lambda r: r[:2])
        values, word, remainders = ([], [], [])
        while record is not None:
            a, e, r, record = record
            values.append(a)
            word.append(e)
            remainders.append(r)
        values.reverse()
        word.reverse()
        remainders.reverse()
        values.append(n)
        if not (values[0] == source and len(word) == K and (sum(word) == E)):
            raise AssertionError('Failed obligation: values[0] == source and len(word) == K and (sum(word) == E)')
        if not all((3 * a + 1 == (b << e) + r and 0 <= r < 1 << e and (r % 18 == 0) for a, b, e, r in zip(values, values[1:], word, remainders))):
            raise AssertionError('Failed obligation: all((3 * a + 1 == (b << e) + r and 0 <= r < 1 << e and (r % 18 == 0) for a, b, e, r in zip(values, values[1:], word, remainders)))')
        result.update(values=values, word=word, remainders=remainders)
    return result
if __name__ == '__main__':
    import sys
    cells = [(17, 27), (41, 65), (94, 149)]
    if len(sys.argv) > 1:
        cells = [tuple(map(int, s.split(','))) for s in sys.argv[1:]]
    out = []
    for K, E in cells:
        row = run(K, E)
        out.append(row)
        print(json.dumps(row), flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
