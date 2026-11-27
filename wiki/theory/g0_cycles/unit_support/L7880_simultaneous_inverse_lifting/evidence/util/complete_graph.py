"""All-height unit support graphs, CONDITIONAL on L7856's finite Pell reduction.

This does not consume or assert independent verification of the label injection.
Each output row and each inverse computation is separately checked exactly.
"""

from .guards import need
from itertools import product
from math import prod
from pathlib import Path
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[1] / 'output'
from .pell_interface import fundamental, local_data, pell_step, valuation
from .selection import fixture, factors, smooth, inverse


def complete(ps, m):
    S = [2, m] + ps
    records, rows = ([], {1: {}, -1: {}})
    start = time.monotonic()
    for exponents in product((0, 1), repeat=len(ps) + 1):
        D = m * prod((p**a for p, a in zip([2] + ps, exponents)))
        u, v, period = fundamental(D)
        record = dict(
            D=D, period=period, fundamental_bits=[u.bit_length(), v.bit_length()]
        )
        if not smooth(v, S):
            record['excluded'] = True
            records.append(record)
            continue
        local = {p: local_data(D, u, v, p) for p in S}
        K = prod((p**c for p, (_, c) in local.items()))
        limit = max(3, 2 * (K - 1).bit_length() + 2)
        x, y = (1, 0)
        hits = []
        for j in range(1, limit + 1):
            x, y = pell_step(x, y, u, v, D)
            for p, (r, b) in local.items():
                need(
                    valuation(y, p) == (b + valuation(j, p) if j % r == 0 else 0),
                    'exact obligation at source line 40',
                )
            if not smooth(y, S) or x % 2 == 0:
                continue
            t = (x - 1) // 2
            need(
                smooth(t, S) and smooth(t + 1, S), 'exact obligation at source line 44'
            )
            hits.append([j, t])
            for sign in (1, -1):
                Q = t if sign == 1 else t + 1
                P = Q + sign
                if Q % m or Q % (m * m) == 0 or Q % 2 == 0:
                    continue
                a = valuation(P, 2)
                n, nxt = (Q // m, P // 2**a)
                need(a >= 1 and n % 2 and nxt % 2, 'exact obligation at source line 53')
                need(
                    smooth(n, ps) and smooth(nxt, ps),
                    'exact obligation at source line 54',
                )
                need(m * n + sign == 2**a * nxt, 'exact obligation at source line 55')
                rows[sign][n] = (nxt, a)
        need(2**limit > K * (limit + 1), 'exact obligation at source line 57')
        record.update(
            excluded=False, fundamental=[u, v], local=local, K=K, limit=limit, hits=hits
        )
        records.append(record)
    return dict(
        support=S,
        records=records,
        rows={
            sign: [[n, a, nxt] for n, (nxt, a) in sorted(es.items())]
            for sign, es in rows.items()
        },
        elapsed=time.monotonic() - start,
    )


def run():
    out = {}
    for name, start, m, c in [
        ('M5', 5, 3, -1),
        ('M17', 17, 3, -1),
        ('F13', 13, 5, 1),
        ('F17', 17, 5, 1),
        ('P7', 7, 3, 1),
        ('R47_units', 65, 3, 47),
    ]:
        data = fixture(start, m, c)
        ps = sorted(set().union(*(factors(n) for n in data['states'])) - {2, m})
        record = complete(ps, m)
        ns, aa = (data['states'], data['word'])
        candidates = set((n for rows in record['rows'].values() for n, _, _ in rows))
        lifts, congruent = ([], [])
        if data['cyclic']:
            for j, n in enumerate(ns):
                for t in candidates:
                    if t == n or (t - n) % m ** len(ns):
                        continue
                    vals = inverse(t, aa[j:] + aa[:j], m, c)
                    need(
                        all((v.denominator == 1 and v > 0 for v in vals)),
                        'exact obligation at source line 84',
                    )
                    row = dict(phase=j, seed=t, inverse_states=list(map(str, vals)))
                    congruent.append(row)
                    if all((smooth(v.numerator, ps) for v in vals)):
                        lifts.append(row)
        record.update(
            fixture=data, nonfixed_congruences=congruent, supported_lifts=lifts
        )
        out[name] = record
        print(
            name,
            'conditional complete rows (+,-)',
            [len(record['rows'][sign]) for sign in (1, -1)],
            'congruent',
            len(congruent),
            'full lifts',
            len(lifts),
            'seconds',
            round(record['elapsed'], 3),
            flush=True,
        )
        (ROOT / 'complete_graph.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    run()
