"""The named wall-supply first test, exact on four additional admissible walls."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
from joint_bracket import run, R, PIJ, RHO, PICOL, make_tail
from wall_words import wall_constants

def primes(n):
    ans = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            ans.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ans.append(n)
    return ans

def order2(n):
    phi = n
    for p in primes(n):
        phi = phi // p * (p - 1)
    order = phi
    for p in primes(phi):
        while order % p == 0 and pow(2, order // p, n) == 1:
            order //= p
    if not pow(2, order, n) == 1:
        raise ValueError('Failed mathematical obligation: pow(2, order, n) == 1')
    return order

def decode(code):
    last = code % 3
    code //= 3
    b = code % 2
    code //= 2
    s = code % 6
    code //= 6
    q2 = code % 3
    code //= 3
    q1 = code % 3
    g = code // 3
    return (g, q1, q2, s, b, last)

def pool(r, name):
    total, m = (r['joint_period'], r['parity_length'])
    lo, hi = (F(r['log_lower']), F(r['log_upper']))
    counts, rates = (defaultdict(int), defaultdict(F))
    for code, count in enumerate(r[name + '_counts']):
        g, q1, q2, s, b, x = d = decode(code)
        key = (g, q1, q2, ('l2', R[s][1]) if name == '2to1' and b == 1 else ('pair', *R[s]), b, x)
        counts[key] += count
        rates[key] += PIJ[s] * (RHO[x] / 54 if name == '2to1' else PICOL[x] / 108)
    lower = {k: lo * rates[k] - m * F(n, total) for k, n in counts.items()}
    upper = {k: hi * rates[k] - m * F(n, total) for k, n in counts.items()}
    worst = min(lower, key=lower.get)
    ratio_key = max(counts, key=lambda k: F(counts[k], total) / rates[k])
    return {'cells': len(counts), 'proved_positive': sum((x > 0 for x in lower.values())), 'proved_negative': sum((x < 0 for x in upper.values())), 'worst_lower_margin': str(lower[worst]), 'worst_upper_margin': str(upper[worst]), 'worst_margin_cell': worst, 'max_frequency_over_rate': str(F(counts[ratio_key], total) / rates[ratio_key]), 'allowed_ratio_lower': str(lo / m), 'allowed_ratio_upper': str(hi / m)}

def test(K):
    word, k, m, b, D = wall_constants(K)
    if not (D > 0 and gcd(D, 6) == 1 and (b % 3 != 0) and ('111' not in word * 2)):
        raise ValueError("Failed mathematical obligation: D > 0 and gcd(D, 6) == 1 and (b % 3 != 0) and ('111' not in word * 2)")
    period = order2(D // gcd(b, D))
    if not period <= 10 ** 7:
        raise ValueError('Failed mathematical obligation: period <= 10 ** 7')
    nbits = 4 * m + 8
    x = -b * pow(D, -1, 2 ** nbits) % 2 ** nbits + 2 ** nbits
    while x % 3 == 0:
        x += 2 ** nbits
    for i in range(4 * m + 4):
        if not (x > 1 and x % 3 != 0 and (x % 8 != 7)):
            raise ValueError('Failed mathematical obligation: x > 1 and x % 3 != 0 and (x % 8 != 7)')
        if not x % 2 == int(word[i % m]):
            raise ValueError('Failed mathematical obligation: x % 2 == int(word[i % m])')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    digits, _ = make_tail(K, period)
    raw = digits.tobytes()
    reset_position = (raw + raw[:4]).find(bytes((1, 0, 0, 1, 0)))
    if not reset_position >= 0:
        raise ValueError('Failed mathematical obligation: reset_position >= 0')
    result = run(K, period)
    result.update({'denominator': D, 'offset': b, 'common_reset_position': reset_position, 'guarded_positive_witness_steps': 4 * m})
    summary = {k: v for k, v in result.items() if not k.endswith('_counts') and k not in ('1to2', '2to1')}
    summary.update({name + '_pooled': pool(result, name) for name in ('1to2', '2to1')})
    for name in ('1to2', '2to1'):
        checked = summary[name + '_pooled']
        if not checked['proved_negative'] > 0:
            raise ValueError("Failed mathematical obligation: checked['proved_negative'] > 0")
        if not checked['proved_positive'] + checked['proved_negative'] == checked['cells']:
            raise ValueError("Failed mathematical obligation: checked['proved_positive'] + checked['proved_negative'] == checked['cells']")
    print(json.dumps(summary), flush=True)
    return (result, summary)
if __name__ == '__main__':
    records = [test(K) for K in (3, 4, 5, 7)]
    (Path(__file__).resolve().parents[1] / 'output').joinpath('additional_walls_out.json').write_text(json.dumps(records, indent=2) + '\n')
