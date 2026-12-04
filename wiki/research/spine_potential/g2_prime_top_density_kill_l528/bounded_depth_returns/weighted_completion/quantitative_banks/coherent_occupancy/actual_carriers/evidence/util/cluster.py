"""First test and prices for the two-cluster actual-clock carrier theorem.

For S=A union (d+B), A,B nonempty subsets of [0,ell], 0 in A, d>ell,
put L=3*2^ell, J*=2184*L*|B| and delta=3^k/2^d-1>0.
If delta*J*<=1/10, U=L*ceil(20/delta) gives every sector and offset
six-code zero average <=1049/3645. This is a paid actual-clock bound.
It does not supply all-support geometry or an original integer certificate.
"""
from .checks import need
from fractions import Fraction as F
import heapq
import importlib
import math
from pathlib import Path
import sys
import types
from flint import fmpz
from .local_carry import CODES, RADIX, need
sys.dont_write_bytecode = True

def histogram(ns):
    common = math.lcm(*ns)
    period = RADIX * common
    steps = [common // n for n in ns]
    heap = [(step, i) for i, step in enumerate(steps)]
    heapq.heapify(heap)
    current = [0] * len(ns)
    code, last = (0, 0)
    mass = [0] * 64
    while heap:
        t = heap[0][0]
        mass[code] += t - last
        while heap and heap[0][0] == t:
            _, i = heapq.heappop(heap)
            new = CODES[t // steps[i] % RADIX]
            code ^= current[i] ^ new
            current[i] = new
            if t < period:
                heapq.heappush(heap, (t + steps[i], i))
        last = t
    need(last == period and sum(mass) == period and (code == 0), 'complete code histogram')
    need(max(mass) * 729 <= 64 * period, 'all 64 code atoms')
    return [F(v, period) for v in mass]

def run():
    directory = Path(__file__).resolve().parents[3] / 'evidence/util'
    package = types.ModuleType('cluster_sector_data')
    package.__path__ = [str(directory)]
    sys.modules[package.__name__] = package
    intervals = importlib.import_module(package.__name__ + '.intervals')
    ell = 5
    support = list(range(ell + 1))
    rows = []
    for lo, hi, ns in intervals.sector_frequencies(ell, support):
        atom = histogram(ns)
        triple = histogram([3 * n for n in ns])
        need(atom == triple, 'common-three scaling preserves the complete law')
        rows.append({'sector': [str(lo), str(hi)], 'frequencies': ns, 'maximum_atom': str(max(atom)), 'atoms': [str(x) for x in atom]})
    d, k = (16785921, 10590737)
    p, q = (fmpz(3) ** k, fmpz(2) ** d)
    delta_numerator = p - q
    L = 3 * 2 ** ell
    J = 2184 * L * len(support)
    need(delta_numerator > 0 and 10 * J * delta_numerator <= q, 'exact near-return price')
    V = int((20 * q + delta_numerator - 1) // delta_numerator)
    need(V * delta_numerator >= 20 * q, 'complete beat averaging length')
    U = L * V
    r = 2 * len(support)
    H, h = (1, 0)
    while H < 20 * r * U:
        H *= 3
        h += 1
    beta = F(1049, 3645)
    phase = beta + F(r * U, H)
    need(beta < F(1, 3) and phase < F(2, 5), 'fully charged cluster consumer')
    out = {'ell': ell, 'A': support, 'B': support, 'd': d, 'k': k, 'span': d + ell, 'L': L, 'J_upper': J, 'V': V, 'U': U, 'r': r, 'H': H, 'h': h, 'beta': str(beta), 'phase_bound': str(phase), 'exact_delta_price': True, 'all_code_histograms': rows, 'scope': 'All sectors and offsets follow from the written carrier theorem; histogram tests are finite.'}
    return out
