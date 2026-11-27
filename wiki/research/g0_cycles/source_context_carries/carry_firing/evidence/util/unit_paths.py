"""Check every unit state of three bulk-accelerated legal firing orders.

An entire bulk can be skipped when an untouched coordinate is not Mersenne.
Otherwise the decreasing coordinate enumerates all possible Mersenne endpoints
in logarithmic time. No intermediate unit state is omitted by this test.
The parallel order is its forward sequentialization, a legal unit order.
"""
from pathlib import Path
import json
from stable_carries import source, require
from checkpoint_paths import checkpoint

from locations import ASSETS, OUTPUT as HERE
def mersenne(value):
    return value >= 0 and value & (value + 1) == 0


def inspect_bulk(word, xs, q, chips, fired, i, count):
    k = len(word)
    j = (i + 1) % k
    require(k >= 3 and count > 0, 'bulk inspection domain')
    if any(not mersenne(chips[r]) for r in range(k) if r not in (i, j)):
        return None, 0
    p = 2 ** word[i]
    candidates = []
    for h in range((chips[i] + 1).bit_length()):
        loss = chips[i] + 1 - 2 ** h
        if loss < p or loss % p:
            continue
        n = loss // p
        if n > count or not mersenne(chips[j] + 3 * n):
            continue
        candidates.append(n)
    checks = 0
    for n in sorted(candidates):
        middle = chips[:]
        middle[i] -= p * n
        middle[j] += 3 * n
        tally = fired[:]
        tally[i] += n
        checks += 1
        result = checkpoint(word, xs, q, middle, tally)
        if result:
            result['inside_bulk_unit'] = n
            result['inside_bulk_total'] = count
            return result, checks
    return None, checks


def complete_path(word, q, mode):
    _, xs = source(word)
    k = len(word)
    chips, fired = [q] * k, [0] * k
    bulks = checks = 0
    while True:
        moved = False
        if mode == 'parallel_sequentialized':
            moves = [c // 2 ** e for c, e in zip(chips, word)]
            order = range(k)
        else:
            moves = None
            order = range(k) if mode == 'forward' else range(k - 1, -1, -1)
        for i in order:
            n = moves[i] if moves is not None else chips[i] // 2 ** word[i]
            if not n:
                continue
            moved = True
            ans, tested = inspect_bulk(word, xs, q, chips, fired, i, n)
            checks += tested
            bulks += 1
            if ans:
                return {'bulks': bulks, 'exact_Mersenne_states': checks, 'hit': ans}
            require(chips[i] >= 2 ** word[i] * n, 'legal bulk')
            chips[i] -= 2 ** word[i] * n
            chips[(i + 1) % k] += 3 * n
            fired[i] += n
        if not moved:
            return {'bulks': bulks, 'exact_Mersenne_states': checks,
                    'unit_firings_covered': sum(fired), 'hit': None}


def main():
    fixtures = json.loads((HERE / 'lifted_targets.json').read_text())
    results = []
    for row in fixtures:
        if row['name'] == 'five17':
            continue
        for mode in ('forward', 'reverse', 'parallel_sequentialized'):
            result = {'name': row['name'], 'load': row['load'], 'mode': mode,
                      **complete_path(row['word'], row['load'], mode)}
            results.append(result)
            print(json.dumps(result), flush=True)
    (HERE / 'unit_paths.json').write_text(json.dumps(results, indent=2) + '\n')


if __name__ == '__main__':
    main()
