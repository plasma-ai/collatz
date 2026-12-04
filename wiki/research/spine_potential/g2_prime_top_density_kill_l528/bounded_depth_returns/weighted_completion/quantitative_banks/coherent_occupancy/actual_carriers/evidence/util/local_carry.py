"""Exact local carry operator for actual 2/3 clocks, without a period sweep.

All phase offsets in a specified window are retained. An integer starting
offset is a residue mod 2^M, and cannot be silently replaced by fewer bits.
The tests below give a counterexample to that proposed state compression.
They do not prove a uniform maximum over all initial states.
"""
from .checks import need
from fractions import Fraction as F
import heapq
import importlib
from pathlib import Path
import sys
import types
sys.dont_write_bytecode = True
DEPTH = 6
RADIX = 3 ** DEPTH
CODES = [sum((j // 3 ** (DEPTH - 1 - k) % 3 % 2 << k for k in range(DEPTH))) for j in range(RADIX)]

def first_sector(support):
    exponents = []
    for s in support:
        a = 0
        while 3 ** a < 2 ** s:
            a += 1
        exponents.append(a)
    return exponents

def sweep(support, exponents, start, width):
    """Integrate the six-code zero event on [start,start+width] exactly.

    The grid Z=3^(max(a)+6) contains all breaks for integer start/width.
    Rational endpoints can be handled by multiplying Z by their denominators.
    Each row has integer step 2^s 3^(max(a)-a), so the queue processes exactly
    the simultaneous carries, using O(|S|) memory independent of 2^M.
    """
    need(isinstance(start, int) and isinstance(width, int) and (width > 0), 'integer input')
    am = max(exponents)
    scale = 3 ** (am + DEPTH)
    steps = [2 ** s * 3 ** (am - a) for s, a in zip(support, exponents)]
    endpoint = width * scale
    residue = [start * scale // step for step in steps]
    current = [CODES[k % RADIX] for k in residue]
    code = 0
    for c in current:
        code ^= c
    heap = [(step - start * scale % step, i) for i, step in enumerate(steps)]
    heapq.heapify(heap)
    last, good, events, row_carries = (0, 0, 0, 0)
    while heap[0][0] < endpoint:
        t = heap[0][0]
        if code == 0:
            good += t - last
        while heap and heap[0][0] == t:
            _, i = heapq.heappop(heap)
            residue[i] += 1
            new = CODES[residue[i] % RADIX]
            code ^= current[i] ^ new
            current[i] = new
            heapq.heappush(heap, (t + steps[i], i))
            row_carries += 1
        last = t
        events += 1
    if code == 0:
        good += endpoint - last
    need(0 <= good <= endpoint, 'invalid event integral')
    frequencies = [F(3 ** a, 2 ** s) for s, a in zip(support, exponents)]
    event_bound = sum(((RADIX * width * f).__floor__() + 2 for f in frequencies))
    need(row_carries <= event_bound, 'event complexity bound')
    return (F(good, endpoint), {'events': events, 'row_carries': row_carries, 'event_bound': event_bound, 'grid_bits': scale.bit_length()})

def independent_small_check():
    directory = Path(__file__).resolve().parents[3] / 'evidence/util'
    pkg = types.ModuleType('local_carry_comparator')
    pkg.__path__ = [str(directory)]
    sys.modules[pkg.__name__] = pkg
    intervals = importlib.import_module(pkg.__name__ + '.intervals')
    M, support, width = (4, [0, 1, 3, 4], 3)
    exponents = first_sector(support)
    ns = [3 ** a * 2 ** (M - s) for s, a in zip(support, exponents)]
    good, period = intervals.runs(ns, DEPTH)
    rows = []
    for start in (0, 1, 5, 8, 13):
        local, stats = sweep(support, exponents, start, width)
        lo, hi = (F(start, 2 ** M), F(start + width, 2 ** M))
        total = F(0)
        for cycle in range(2):
            for a, b in good:
                left, right = (F(a, period) + cycle, F(b, period) + cycle)
                total += max(F(0), min(hi, right) - max(lo, left))
        other = total / (hi - lo)
        need(local == other, 'local and period operators disagree')
        rows.append({'start': start, 'mean': str(local), **stats})
    return rows

def offset_bit_counterexample():
    M, a = (1054, 665)
    alpha = F(3 ** a, 2 ** M)
    need(1 < alpha < F(10001, 10000), 'wrong first clock sector')
    rows = []
    for start in (0, 2 ** (M - 1)):
        mean, stats = sweep([0, M], [0, a], start, 1)
        rows.append({'start': '0' if start == 0 else '2^1053', 'mean': str(mean), 'mean_diagnostic': float(mean), **stats})
    high, low = [F(row['mean']) for row in rows]
    need(high > F(49, 50), 'aligned local mass is not high enough')
    need(low < F(1, 50), 'half-shift local mass is not low enough')
    need(high - low > F(24, 25), 'insufficient state compression counterexample')
    need((alpha * 2 ** (M - 1)).denominator == 2, 'missing high carry bit')
    paid_rows = []
    for start in (0, 2 ** (M - 1)):
        mean, stats = sweep([0, M], [0, a], start, M + 1)
        paid_rows.append({'start': '0' if start == 0 else '2^1053', 'U': M + 1, 'mean': str(mean), 'mean_diagnostic': float(mean), **stats})
        need(mean < F(1, 3), 'paid two-state first test failed')
    return {'M': M, 'support': [0, M], 'exponents': [0, a], 'relative_gap': str(alpha - 1), 'unit_rows': rows, 'difference': str(high - low), 'paid_rows': paid_rows, 'scope': 'Compression counterexample at U=1; two paid offsets are not every offset.'}

def dense_first_test():
    M = 24
    support = list(range(M + 1))
    exponents = first_sector(support)
    rows = []
    for start in (0, 2 ** (M - 1)):
        mean, stats = sweep(support, exponents, start, M + 1)
        need(mean < F(1, 3), 'dense actual first test failed')
        rows.append({'start': start, 'U': M + 1, 'mean': str(mean), 'mean_diagnostic': float(mean), **stats})
    return {'M': M, 'support': support, 'exponents': exponents, 'rows': rows, 'scope': 'First sector, two actual offsets; no all-offset or growing-support theorem.'}

def run():
    result = {'cross_check': independent_small_check()}
    result['offset_bits'] = offset_bit_counterexample()
    result['dense'] = dense_first_test()
    return result
