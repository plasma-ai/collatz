"""Exact finite later-position mirror repairs; no all-depth absence inferred."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

def checks():
    p = Path(__file__).resolve().parents[3] / 'evidence/util/inverse_bank.py'
    spec = spec_from_file_location('source_bank', p)
    bank = module_from_spec(spec)
    spec.loader.exec_module(bank)
    out = []
    for k in [7, 9, 11, 15]:
        n = 8 ** k - 5
        odds = 0
        y = n
        tested = []
        hit = None
        for t in range(3 * k + 5):
            record = bank.search_actual(n, t, odds + 1, nodecap=1000000)
            tested.append([t, odds + 1, record['nodes'], record.get('paid') is not False])
            if record.get('paid') is not False:
                hit = record
                break
            odds += y % 2
            y = bank.step(y, 3, 1)
        out.append(dict(k=k, n=n, tests=tested, first_hit=hit))
    repair = []
    n = 8 ** 15 - 5
    for t in [1, 7, 22, 49]:
        odds = sum(bank.word_of(n, t, 3, 1))
        trials = []
        for extra in [2, 4, 7, 10]:
            record = bank.search_actual(n, t, odds + extra, nodecap=1000000)
            trials.append(record)
            if record.get('paid') is not False:
                break
        repair.append(dict(n=n, t=t, trials=trials))
    values = [n]
    while values[-1] != 1:
        if len(values) > 10000 or values[-1] in values[:-1]:
            raise RuntimeError('no certified cycle entry within explicit guard')
        values.append(bank.step(values[-1], 3, 1))
    first_descent = next((t for t, x in enumerate(values) if x < n))
    depth = lambda x: (x + 1 & -(x + 1)).bit_length() - 1
    pd_checks = []
    for t in [0, 7, 22, 45, 46, 47, 48, 49, 50]:
        envelope = max((3 * depth(x) - 2 * (s - t) for s, x in enumerate(values) if s >= t))
        pd_checks.append(dict(t=t, x=values[t], depth=depth(values[t]), envelope=envelope, pd=envelope == 3 * depth(values[t])))
    later = []
    for t in range(50, first_descent):
        record = bank.search_actual(n, t, 8, nodecap=1000000)
        if record.get('paid') is not False:
            envelope = max((3 * depth(x) - 2 * (s - t) for s, x in enumerate(values) if s >= t))
            record.update(depth=depth(values[t]), complete_envelope=envelope, pd=envelope == 3 * depth(values[t]))
            later.append(record)
            break
    return dict(one_extra=out, mixed_repair=repair, later_short_word=later, large_source_trajectory=values, first_descent=first_descent, pd_checks=pd_checks)
