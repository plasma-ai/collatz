"""Independently reconstruct each payment column from a raw physical suffix."""
import json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from .cohort_compression import geometry
from util.clipped_records import step
ROOT = Path(__file__).resolve().parents[2] / 'assets' / 'paid'

def check(N, full):
    g = geometry(N, full)
    variables, rows, incoming, active, aggregate, edges, parents, counts = g
    active = set(active)
    columns = {r: {} for r in active}
    for c, k, z in aggregate:
        for r, a in c.items():
            if a:
                columns[r][z] = a
    censused = omitted = 0
    for r in sorted(active):
        expected = defaultdict(F, {r: F(-1)})
        x, peak, h2 = (r, r, F(1))
        seen = set()
        o = m = b = 0
        while x not in seen:
            seen.add(x)
            odd = x & 1
            if odd:
                b = 3 * b + (1 << m)
                o += 1
            m += 1
            h2 *= F(9 if odd else 1, 4)
            x = step(x)
            if not (1 << m) * x == 3 ** o * r + b:
                raise ValueError('exact mathematical obligation failed')
            new_record = x > peak
            peak = max(peak, x)
            if new_record and x in active:
                expected[x] += F(2 * x - 1, 2 * x) ** 6 * h2
                break
            if x in active:
                if peak <= 64 * x:
                    factor = 1 - F(2 * x - 1, 2 * x) ** 6 if odd else F(1)
                    if not full and odd:
                        factor = F(0)
                    expected[x] -= factor * h2
                    censused += 1
                else:
                    omitted += 1
        expected = {z: a for z, a in expected.items() if a}
        if not expected == columns[r]:
            raise ValueError(('raw column mismatch', r))
    out = {'N': N, 'full_slack': full, 'raw_physical_columns_checked': len(active), 'included_nonrecord_visits': censused, 'physically_omitted_nonrecord_visits': omitted, 'full_affine_clock_checked_at_every_step': True}

def noncyclic_scope(N):
    known = {1, 2}
    peak = 2
    for y in range(3, N + 1):
        x = y
        path = []
        local = set()
        while x not in known:
            if not x not in local:
                raise ValueError(('new cycle', y, x))
            if not len(path) < 1000000:
                raise ValueError('declared computational first-test guard')
            local.add(x)
            path.append(x)
            peak = max(peak, x)
            x = step(x)
        known.update(path)
    out = {'N': N, 'all_sources_3_to_N_reach_ordinary_cycle': True, 'all_tested_active_records_noncyclic': True, 'maximum_visited': peak, 'verified_integer_states': len(known)}
