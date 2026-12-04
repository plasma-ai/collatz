"""Exact positive-integer heavy first descents and fixed-pole precision costs."""
from fractions import Fraction as F
import json
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)

def floor_log2_power3(k):
    return (3 ** k).bit_length() - 1

def word(r):
    prefixes = [floor_log2_power3(j) for j in range(r)]
    A = floor_log2_power3(r) + 1
    prefixes.append(A)
    aa = [prefixes[j + 1] - prefixes[j] for j in range(r)]
    require(all((a >= 1 for a in aa)), 'failed check at source line 19')
    C, total = (0, 0)
    for a in aa:
        C = 3 * C + 2 ** total
        total += a
    D = 2 ** A - 3 ** r
    x = F(C, D)
    require(x > 0, 'failed check at source line 26')
    require(all((3 ** j > 2 ** prefixes[j] for j in range(1, r))), 'failed check at source line 27')
    return (aa, A, C, D, x)

def integer_shadow(aa, A, x, repetitions):
    k = len(aa) * repetitions
    precision = A * repetitions + 1
    modulus = 2 ** precision
    n = x.numerator * pow(x.denominator, -1, modulus) % modulus
    while n <= x:
        n += modulus
    start = n
    vals = [n]
    for a in aa * repetitions:
        t = 3 * n + 1
        require(t % 2 ** (a + 1) == 2 ** a, 'failed check at source line 42')
        n = t >> a
        require(n > 0 and n % 2, 'failed check at source line 44')
        vals.append(n)
    alpha = F(3 ** k, 2 ** (A * repetitions))
    require(n == x + alpha * (start - x), 'failed check at source line 47')
    require(n < start, 'failed check at source line 48')
    for j in range(repetitions):
        lap_start = vals[j * len(aa)]
        require(vals[(j + 1) * len(aa)] < lap_start, 'failed check at source line 51')
        require(all((v > lap_start for v in vals[j * len(aa) + 1:(j + 1) * len(aa)])), 'failed check at source line 52')
    heavy = 9228 ** k > 3075 ** k * 2 ** (A * repetitions)
    require(heavy, 'failed check at source line 55')
    precision_cost = None
    if modulus > x.numerator and x.denominator > 1:
        require((x.denominator * start - x.numerator) % modulus == 0, 'failed check at source line 58')
        require(x.denominator * start - x.numerator >= modulus, 'failed check at source line 59')
        precision_cost = 'd*n-p >= 2^(A*repetitions+1)'
    return dict(repetitions=repetitions, depth=k, source=str(start), endpoint=str(n), source_bits=start.bit_length(), maximum=str(max(vals)), minimum=str(min(vals)), total_exponent=A * repetitions, density_weight_over_rho_power_gt_one=heavy, fixed_pole_precision_lower_bound=precision_cost, lap_endpoint_ratios=[str(F(vals[j * len(aa)], start)) for j in range(repetitions + 1)])
out = []
for r, repeats in ((306, (1, 2, 4)), (4096, (1,))):
    aa, A, C, D, x = word(r)
    require(x.denominator > 1, 'failed check at source line 74')
    rows = [integer_shadow(aa, A, x, J) for J in repeats]
    out.append(dict(r=r, A=A, word=aa, fixed_point=str(x), numerator=str(x.numerator), denominator=str(x.denominator), shadows=rows))
    print('Heavy first-descent profile:', r, A, 'fixed point positive/nonintegral:', x > 0, x.denominator > 1, 'source bits:', [(v['depth'], v['source_bits']) for v in rows], flush=True)
(BASE / 'excursions.json').write_text(json.dumps(out, indent=2))
