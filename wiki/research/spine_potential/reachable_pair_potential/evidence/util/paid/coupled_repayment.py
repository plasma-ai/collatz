"""Exact original-source repayment for the LP band witness."""
import sys, json
from fractions import Fraction as F
from pathlib import Path
from .coupled_test import source_terms
from util.clipped_records import forest
from util.refund_loan_ledger import marked_free

def verify():
    sys.set_int_max_str_digits(100000)
    N = 8192
    payload = json.loads((Path(__file__).resolve().parents[2] / 'assets' / 'paid' / 'allocation_8192_4096_8192.json').read_text())
    q = {(row['source'], row['record']): F(row['q']) for row in payload['discounts']}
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
                    raise ValueError('exact marked repayment obligation')
                cohorts[z][y] = h2 * k2
    spine = [27]
    P = [F(1)]
    E = [F(0)]
    while edges[spine[-1]] and edges[spine[-1]][0] <= N:
        n = spine[-1]
        z, o, m, b = edges[n]
        k2 = F(3 ** (2 * o), 1 << 2 * m)
        g6 = F(2 * z - 1, 2 * z) ** 6
        spine.append(z)
        P.append(P[-1] * g6 * k2)
        E.append(A[z] - k2 * W[n])
    Z = spine[-1]
    index = {z: j for j, z in enumerate(spine)}
    allocated = [F(0)] * len(spine)
    seen = set()
    outstanding = F(0)
    matched_free = matched_nonfree = unreturned = 0
    rows = []
    for j, z in enumerate(spine[1:], 1):
        free, k = marked_free(z, 64 * z)
        terms, nonfree, visited = source_terms(z, 64 * z)
        donors = {y: (h2, F(1), y) for y, h2 in free.items()}
        for y, zz, o, m, b, peak, records, h2 in nonfree:
            eligible = [r for r in records if r <= N]
            discount = q[y, eligible[-1]] if eligible else F(1)
            if not y not in donors:
                raise ValueError('exact marked repayment obligation')
            donors[y] = (h2, discount, peak)
        while (1 << k) * z < Z:
            donors[(1 << k) * z] = (F(1, 4 ** k), F(1), (1 << k) * z)
            k += 1
        tail = F(4, 3) * F(1, 4 ** k)
        supplier = 1 + sum((h2 * discount for h2, discount, H in donors.values()), F(0)) + tail
        g6 = F(2 * z - 1, 2 * z) ** 6
        if not W[z] >= 1 + g6 * A[z] - supplier:
            raise ValueError('exact marked repayment obligation')
        outstanding += P[-1] * tail / P[j] / (Z * Z)
        for y, (h2, discount, H) in donors.items():
            if not y not in seen:
                raise ValueError('exact marked repayment obligation')
            seen.add(y)
            if H < Z:
                r, o, m, b = edges[H]
                ell = index[r]
                if not (ell > j and H != spine[ell - 1]):
                    raise ValueError('exact marked repayment obligation')
                if not spine[ell - 1] < H < r:
                    raise ValueError('exact marked repayment obligation')
                at_peak = cohorts[H][y] * q.get((y, H), F(1))
                if not q.get((y, H), F(1)) == discount:
                    raise ValueError('exact marked repayment obligation')
                raw = F(3 ** (2 * o), 1 << 2 * m) * at_peak
                credit = F(2 * r - 1, 2 * r) ** 6 * raw / P[ell]
                if not credit >= h2 * discount / P[j]:
                    raise ValueError('exact marked repayment obligation')
                allocated[ell] += raw
                if H == y:
                    matched_free += 1
                else:
                    matched_nonfree += 1
                    if y == 1053:
                        rows.append({'source': y, 'donation_endpoint': z, 'prior_maximum': H, 'repayment_endpoint': r, 'donation': str(h2 * discount / P[j]), 'repayment': str(credit)})
            else:
                bound = P[-1] * h2 * discount / P[j] / (Z * Z)
                if not bound <= F(1, y * y):
                    raise ValueError('exact marked repayment obligation')
                outstanding += bound
                unreturned += 1
    for j in range(1, len(spine)):
        if not allocated[j] <= E[j]:
            raise ValueError('exact marked repayment obligation')
    initial = P[-1] * W[27] / (Z * Z)
    actual = W[Z] / (Z * Z)
    lower = initial - outstanding
    if not actual >= lower:
        raise ValueError('exact marked repayment obligation')
    result = {'N': N, 'spine': spine, 'matched_free_sources': matched_free, 'matched_nonfree_sources': matched_nonfree, 'unreturned_finite_sources': unreturned, 'initial_decimal': float(initial), 'outstanding_decimal': float(outstanding), 'lower_decimal': float(lower), 'actual_decimal': float(actual), 'nonfree_fixture': rows}
    result['nonfree_fixture'] = [{k: v for k, v in row.items() if k not in ('donation', 'repayment')} for row in rows]
    return result
