"""First test of source-selected H J^m periodic closure, m unbounded.

Each admitted candidate uses the exact periodic-closure theorem. The finite-selector proof is separate from these bounded checks; neither
establishes global subsystem coverage.
"""
import json
from functools import lru_cache
from pathlib import Path
import periodic_patch as pp
cp = pp.cp
base = lambda A: cp.closed_clock(A, 4)

def candidates(A):
    if not A % 2:
        A >>= cp.v2(A)
    out = {1}
    chunks = []
    for _ in range(6):
        if not cp.enabled(A):
            break
        A, t, row = cp.expanding_chunk(A)
        if (row['r'], row['s']) == (4, 1):
            out.add(row['repeats'])
            if chunks and len(chunks) == 1 and (chunks[0]['r'] < 4) and (chunks[0]['s'] == 1):
                out.add(row['repeats'] + 1)
        chunks.append(row)
    out.add(2 + sum((row['repeats'] for row in chunks)))
    return sorted(out)

@lru_cache(maxsize=None)
def adaptive_clock(A):
    t = base(A)
    if t is not None:
        return t
    for m in candidates(A):
        t = pp.extend_clock(A, pp.H + pp.J * m, base)
        if t is not None:
            return t
    return None

def rank(A):
    t = adaptive_clock(A)
    return cp.old_rank(A) if t is None else (0, t)

def verify():
    report = []
    for m in (1, 2, 3, 8, 31):
        for j in (1, 2, 8):
            for tail in ('', pp.H * 7 + pp.J * 5):
                word = (pp.H + pp.J * m) * j + tail
                A, b = cp.terminal_source(word)
                tops, native = cp.replay(A, word)
                failed = []
                for x, y in zip(tops, tops[1:]):
                    if rank(x) <= rank(y):
                        failed.append((x, y))
                incoming = [2 ** i * A for i in range(6, -1, -1)]
                halving_failed = [(x, y) for x, y in zip(incoming, incoming[1:]) if rank(x) <= rank(y)]
                report.append(dict(m=m, j=j, tail=tail, A=A, b=b, candidates=candidates(A), clock=adaptive_clock(A), expected_clock=len(word), failed=failed, incoming_failed=halving_failed, native_clock=len(native) - 1))
        print('completed m', m, flush=True)
    out = dict(families=report, standing='finite selector for the stated union; no global coverage claim')
    (Path(__file__).resolve().parent.parent / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=2) + '\n')
    if not all((not x['failed'] and (not x['incoming_failed']) and (x['clock'] == x['expected_clock']) for x in report)):
        raise ValueError("all((not x['failed'] and (not x['incoming_failed']) and (x['clock'] == x['expected_clock']) for x in report))")
    print('families', len(report), 'all pass', flush=True)
if __name__ == '__main__':
    verify()
