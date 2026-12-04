"""Amortize sibling refunds AND repeated nonrecord input slack by source.

The finite physical censuses are the ones in the saved FULL allocation.
Every pure-dyadic tail is extended to the SAME physical source bound;
remaining tails are grouped by their odd part, so repeated input charges
are checked against one original-source weight, not several copies.
"""
import json, sys
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
from .coupled_test import source_terms
from .full_slack import extra_terms
from util.clipped_records import forest
from util.refund_loan_ledger import marked_free
ROOT = Path(__file__).resolve().parents[2] / 'assets' / 'paid'
sys.set_int_max_str_digits(100000)

def verify(Y=64, N=2048, start=27):
    data = json.loads((ROOT / f'escape_{Y}_{N}_0_full.json').read_text())
    q = {(d['source'], d['record']): F(d['q']) for d in data['discounts']}
    edges = forest(N)
    cohorts = [{y: F(1)} for y in range(N + 1)]
    W = [F(0)] * (N + 1)
    A = [F(0)] * (N + 1)
    for n in range(1, N + 1):
        W[n] = sum((h2 * q.get((y, n), F(1)) for y, h2 in cohorts[n].items()), F(0))
        if edges[n] and edges[n][0] <= N:
            z, o, m, b = edges[n]
            k2 = F(3 ** (2 * o), 1 << 2 * m)
            A[z] += k2 * W[n]
            for y, h2 in cohorts[n].items():
                if not y not in cohorts[z]:
                    raise ValueError('exact mathematical obligation failed')
                cohorts[z][y] = k2 * h2
    spine = [start]
    P = [F(1)]
    E = [F(0)]
    while edges[spine[-1]] and edges[spine[-1]][0] <= N:
        n = spine[-1]
        z, o, m, b = edges[n]
        k2 = F(3 ** (2 * o), 1 << 2 * m)
        spine.append(z)
        P.append(P[-1] * F(2 * z - 1, 2 * z) ** 6 * k2)
        E.append(A[z] - k2 * W[n])
    Z = spine[-1]
    position = {z: j for j, z in enumerate(spine)}
    source_cap = 64 * Z
    events = defaultdict(list)
    tails = defaultdict(F)
    tail_exponent = {}
    total_charge = F(0)

    def discount(y, records):
        prior = [r for r in records if (y, r) in q]
        return q[y, prior[-1]] if prior else F(1)

    def add_tail(base, k, clock_factor, j, kind, factor):
        while (1 << k) * base <= source_cap:
            y = (1 << k) * base
            h2 = clock_factor / F(4 ** k)
            events[y].append((j, kind, h2, F(1), y))
            k += 1
        v = 0
        odd = base
        while odd % 2 == 0:
            v += 1
            odd //= 2
        t = k + v
        if not (odd not in tail_exponent or tail_exponent[odd] == t):
            raise ValueError('exact mathematical obligation failed')
        tail_exponent[odd] = t
        tails[odd] += P[-1] * factor * clock_factor * F(4 ** v) / P[j] / F(Z * Z)
        return clock_factor * F(4, 3) / F(4 ** k)
    for j, z in enumerate(spine[1:], 1):
        g6 = F(2 * z - 1, 2 * z) ** 6
        slack = 1 - g6
        terms, nonfree, visited = source_terms(z, 64 * z)
        free, k = marked_free(z, 64 * z)
        R = F(1)
        for y, h2 in free.items():
            events[y].append((j, 'sibling', h2, F(1), y))
            R += h2
        for y, zz, o, m, b, H, records, h2 in nonfree:
            qy = discount(y, records)
            events[y].append((j, 'sibling', h2, qy, H))
            R += h2 * qy
        original_tail = F(4, 3) / F(4 ** k)
        R += original_tail
        add_tail(z, k, F(1), j, 'sibling', F(1))
        x = (2 * z - 1) // 3
        extra, raw_tail = extra_terms(x, z, 64 * z)
        Hsum = raw_tail
        for y, records, h2 in extra:
            H = max((y,) + records)
            if not H >= z:
                raise ValueError('exact mathematical obligation failed')
            qy = discount(y, records)
            events[y].append((j, 'input', h2, qy, H))
            Hsum += h2 * qy
        k = 0
        while (1 << k) * x <= 64 * z:
            k += 1
        if not raw_tail == F(9, 4) * F(4, 3) / F(4 ** k):
            raise ValueError('exact mathematical obligation failed')
        add_tail(x, k, F(9, 4), j, 'input', slack)
        if not W[z] >= 1 + g6 * A[z] - R - slack * Hsum:
            raise ValueError('exact mathematical obligation failed')
        total_charge += (R - 1 + slack * Hsum) / P[j]
    allocated = [F(0)] * len(spine)
    finite_charge = F(0)
    outstanding = F(0)
    matched = unreturned = 0
    repeated = 0
    fixtures = []
    for y, es in sorted(events.items()):
        H = es[0][4]
        qy = es[0][3]
        if not all((e[4] == H and e[3] == qy for e in es)):
            raise ValueError('exact mathematical obligation failed')
        if not sum((e[1] == 'sibling' for e in es)) <= 1:
            raise ValueError('exact mathematical obligation failed')
        if not len({(e[0], e[1]) for e in es}) == len(es):
            raise ValueError('exact mathematical obligation failed')
        charge = F(0)
        unit_charge = F(0)
        for j, kind, h2, discount_value, peak in es:
            factor = F(1) if kind == 'sibling' else 1 - F(2 * spine[j] - 1, 2 * spine[j]) ** 6
            unit_charge += factor * h2 / P[j]
            charge += factor * h2 * discount_value / P[j]
        finite_charge += charge
        repeated += len(es) > 1
        if H < Z:
            r, o, m, b = edges[H]
            ell = position[r]
            if not ell > max((e[0] for e in es)):
                raise ValueError('exact mathematical obligation failed')
            if not (H != spine[ell - 1] and spine[ell - 1] < H < r):
                raise ValueError('exact mathematical obligation failed')
            if not q.get((y, H), F(1)) == qy:
                raise ValueError('exact mathematical obligation failed')
            unit_raw = F(3 ** (2 * o), 1 << 2 * m) * cohorts[H][y]
            unit_credit = F(2 * r - 1, 2 * r) ** 6 * unit_raw / P[ell]
            credit = unit_credit * qy
            if not credit >= charge:
                raise ValueError('exact mathematical obligation failed')
            allocated[ell] += unit_raw * qy
            matched += 1
            if y == 1053 or (len(es) > 2 and len(fixtures) < 4):
                fixtures.append({'source': y, 'past_maximum': H, 'q': str(qy), 'events': [(spine[j], kind) for j, kind, *_ in es], 'repayment_endpoint': r, 'unit_charge_equals_unit_repayment': unit_charge == unit_credit, 'unit_charge': str(unit_charge), 'unit_repayment': str(unit_credit)})
        else:
            charge_terminal = P[-1] * charge / F(Z * Z)
            if not charge_terminal <= F(1, y * y):
                raise ValueError('exact mathematical obligation failed')
            outstanding += charge_terminal
            unreturned += 1
    tail_terminal = F(0)
    for odd, coeff in tails.items():
        if not coeff <= F(1, odd * odd):
            raise ValueError(('one original weight per tail source', odd))
        tail_terminal += coeff * F(4, 3) / F(4 ** tail_exponent[odd])
    if not P[-1] * (total_charge - finite_charge) / F(Z * Z) == tail_terminal:
        raise ValueError('exact mathematical obligation failed')
    outstanding += tail_terminal
    for j in range(1, len(spine)):
        if not allocated[j] <= E[j]:
            raise ValueError('exact mathematical obligation failed')
    initial = P[-1] * W[start] / F(Z * Z)
    actual = W[Z] / F(Z * Z)
    if not actual >= initial - outstanding:
        raise ValueError('exact mathematical obligation failed')
    out = {'Y': Y, 'N': N, 'spine': spine, 'matched_sources': matched, 'outstanding_finite_sources': unreturned, 'sources_with_repeated_charges': repeated, 'infinite_tail_odd_parts': len(tails), 'initial_decimal': float(initial), 'outstanding_decimal': float(outstanding), 'lower_decimal': float(initial - outstanding), 'actual_decimal': float(actual), 'fixtures': fixtures}
    out['fixtures'] = [{k: v for k, v in f.items() if k not in ('unit_charge', 'unit_repayment', 'q')} for f in fixtures]
    return out
