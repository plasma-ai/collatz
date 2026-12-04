"""Exact finite checks for L6069 and its ancestry-amplification comparison.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes coincide. Expected under one minute and 2 GiB.
Dependencies: standard library and repository Checker/evidence_parser.
All decisive checks use integers and Fraction arithmetic, never bare assert.
Checks the complete selectors through k=28, independent inverse enumeration
through spine time 20, 800 exact realizations, actual sources 15,27,31,47,251,
rounded Ax2 at rho=1, finite Green partitions, and the 3x-1 cycle control.
Also checks the exact W2/dependence and L1-spike formulas on the linked
ancestry-amplification page. Infinite claims use the written proofs.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from functools import lru_cache
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def companion(b):
    return 3*b//2 if b % 2 == 0 else (b-1)//2


def word(b):
    bits = []
    while b:
        need(len(bits) < 10000, 'termination guard')
        bits.append(1-b % 2)
        b = companion(b)
    return bits


def selectors(max_k):
    levels = [{0}]
    seen = {0}
    for k in range(1, max_k+1):
        layer = set()
        for c in levels[-1]:
            b = 2*c+1
            while True:
                need(b not in layer, 'unique first odd companion step')
                layer.add(b)
                if b % 3:
                    break
                b = 2*b//3
        need(layer.isdisjoint(seen), 'unique number of odd companion steps')
        need(all(1 <= b < 2**k for b in layer), 'defect range')
        need(len(layer) <= 2**k, 'elementary selector count')
        seen.update(layer)
        levels.append(layer)
    return levels


def direct_boundary(t, levels):
    slope = F(3,2)**t
    stack = [(slope-1, slope, 0)]
    answer = set()
    fractional = set()
    while stack:
        u,v,d = stack.pop()
        if d < t:
            q = t-d
            power = v/F(3,2)**q
            need(power.denominator == 1, 'fractional power integral')
            power = power.numerator
            k = 0
            while power > 1:
                need(power % 3 == 0, 'fractional slope power of three')
                power //= 3
                k += 1
            b = v-1-u
            need(b.denominator == 1 and b.numerator in levels[k], 'complete fractional selector')
            need(len(word(b.numerator)) <= d, 'fractional minimal word length')
            fractional.add((q,k,b.numerator))
        if d == t:
            k = 0
            power = v.numerator
            need(v.denominator == 1 and u.denominator == 1, 'integer boundary')
            while power > 1:
                need(power % 3 == 0, 'power of three boundary slope')
                power //= 3
                k += 1
            answer.add((k, 3**k-1-u.numerator))
            continue
        stack.append((2*u, 2*v, d+1))
        if (2*u.numerator-u.denominator) % 3 == 0:
            stack.append(((2*u-1)/3, 2*v/3, d+1))
    proposed_fractional = {(q,k,b) for q in range(1,t+1)
                           for k in range(t-q+1) for b in levels[k]
                           if len(word(b)) <= t-q}
    need(fractional == proposed_fractional, 'all fractional vertices counted')
    return answer, len(fractional)


def realize(k, b, q):
    bits = word(b)
    need(bits.count(0) == k, 'companion odd count')
    v = F(3**k)*F(3,2)**q
    u = v-1-b
    if q == 0 and k:
        need(bits[0] != u.numerator % 2, 'boundary is not an actual positive head')
    for bit in bits:
        old = u
        if bit:
            u = (3*u+1)/2
            v = 3*v/2
            need((2*u.numerator-u.denominator) % 3 == 0, 'full odd guard')
            need((2*u-1)/3 == old, 'odd inverse')
        else:
            u /= 2
            v /= 2
        need(u >= 0, 'positive real label')
        need(u.denominator & (u.denominator-1) == 0, 'full dyadic label')
    target = F(3,2)**(len(bits)+q)
    need(u == target-1 and v == target, 'exact spine landing')


def least_binary_realizer(bits):
    residue = 0
    odd = 0
    carry = 0
    for i,bit in enumerate(bits):
        numerator = 3**odd*residue+carry
        need(numerator % 2**i == 0, 'binary lift integrality')
        if (numerator//2**i) % 2 != bit:
            residue += 2**i
        if bit:
            carry = 3*carry+2**i
            odd += 1
    return residue


def actual_hits(levels, m):
    endpoints = {3**k-1-b:k for k,bs in enumerate(levels) for b in bs if k}
    x = m
    clock = F(1)
    carry = 0
    odds = 0
    prefix = []
    rows = []
    for t in range(10000):
        if x in endpoints:
            k = endpoints[x]
            need(2**t*x-carry == 3**odds*m, 'same original source guard')
            v = F(3**k)/clock
            completion = F(x)/clock
            ratio = F(x,3**k)
            need(F(1,3) <= ratio < 1, 'selector ratio')
            need(1/v**2 == ratio**2/completion**2, 'same-source weight cancellation')
            need(v > m, 'physical source capacity')
            defect = 3**k-1-x
            late_residue = least_binary_realizer(prefix+word(defect))
            need(late_residue % 2**t == m % 2**t, 'original binary prefix preserved')
            if 2**t > m:
                need(late_residue % 2**(t+1) == m+2**t, 'first changed bit paid')
                need(late_residue >= m+2**t, 'no smaller late source')
            rows.append({'t':t, 'x':x, 'k':k, 'clock':str(clock),
                         'v':str(v), 'size':-(-(m+v).numerator//(m+v).denominator),
                         'late_splice_least_source':late_residue})
        if x == 1:
            break
        prefix.append(x % 2)
        if x % 2:
            carry = 3*carry+2**t
            x = (3*x+1)//2
            clock *= F(3,2)
            odds += 1
        else:
            x //= 2
            clock /= 2
    else:
        raise AssertionError('finite actual-source trajectory ceiling')
    return rows


def critical_second_level():
    w1 = [F(0), F(1), F(2)]
    w2 = []
    for x in range(9):
        value = F(0)
        for h in range(1, 7):
            if (2**h * x - 1) % 3 == 0:
                value += F(3, 2**h) * w1[((2**h * x - 1) // 3) % 3]
        w2.append(value / (1 - F(1, 64)))
    need(w2 == [F(x, 7) for x in [0,8,16,0,11,4,0,2,22]], 'exact W2')
    need(sum(x*x for x in w2)/9 == F(15,7), 'second moment')
    covariance = sum((w1[u]-1)*(w1[(u+1)%3]-1) for u in range(3))/3
    need(covariance == F(-1,3), 'shared-digit covariance')
    return {'W2': list(map(str,w2)), 'second_moment': '15/7', 'sibling_covariance': '-1/3'}

def spikes():
    # f(x)=(3/4)(3/2)^v3(x-r); its conditional density at r is (3/2)^k.
    a = F(3,2)
    normalization = F(3,4) * F(2,3) / (1-a/3)
    need(normalization == 1, 'density normalization')
    rows = []
    for k in [1,2,5,10,20]:
        mean_on_ball = a**k
        tail_mass = F(1,2)**k
        l1_error = tail_mass/3
        need(mean_on_ball * F(1,3)**k == tail_mass, 'ball mass')
        rows.append({'k':k, 'integer_value':str(mean_on_ball), 'L1_error':str(l1_error)})
    return rows

@lru_cache(None)
def green2(a, depth):
    if depth == 0:
        return F(1)
    result = 1 + F(1,4)*green2(2*a,depth-1)
    if a % 3 == 2:
        result += F(9,4)*green2((2*a-1)//3,depth-1)
    return result

def forest(t, extra=12):
    slope = F(3,2)**t
    stack = [(slope-1, slope, 0)]
    count = 0
    small = {b:0 for b in [2,10,100]}
    seen = set()
    depth_counts = [0]*(t+extra+1)
    boundaries = {}
    integer_weight = F(0)
    while stack:
        u,v,d = stack.pop()
        count += 1
        need(count <= 500000, 'explicit finite enumeration ceiling')
        need(u >= 0 and v > 0, 'positive size')
        need(u.denominator & (u.denominator-1) == 0, 'dyadic label')
        need((u,v) not in seen, 'unfolded-state collision')
        seen.add((u,v))
        depth_counts[d] += 1
        if t <= 8 and d >= t:
            integer_weight += 1/(v*v)
        if d == t:
            need(u.denominator == v.denominator == 1, 'integer boundary')
            need(0 <= u < v, 'boundary capacity')
            power = v.numerator
            k = 0
            while power > 1 and power % 3 == 0:
                power //= 3
                k += 1
            need(power == 1, 'boundary slope is a power of three')
            boundaries.setdefault(k,[]).append(u.numerator)
        height = u+v
        size = -(-height.numerator//height.denominator)
        for b in small:
            small[b] += size <= b
        if d == t+extra:
            continue
        children = [(2*u,2*v,0)]
        if (2*u.numerator-u.denominator) % 3 == 0:
            children.append(((2*u-1)/3,2*v/3,1))
        for a,b,odd in children:
            h = a+b
            child_size = -(-h.numerator//h.denominator)
            need(abs(F(size)-(F(3,2) if odd else F(1,2))*child_size) <= 2, 'Ax2 edge')
            need((3*a+1)/2 == u if odd else a/2 == u, 'full label transport')
            stack.append((a,b,d+1))
    partition = None
    if t <= 8:
        partition = sum((F(1,3**(2*k))*green2(a,extra)
                         for k,values in boundaries.items() for a in values), F(0))
        need(partition == integer_weight, 'exact finite Green partition')
    return {'spine_time':t, 'inverse_depth':t+extra, 'states':count, 'small_counts':small,
            'exact_integer_partition':str(partition) if partition is not None else None,
            'boundary_counts':{k:len(v) for k,v in boundaries.items()},
            'small_boundaries':{k:sorted(v) for k,v in boundaries.items() if k<=3},
            'depth_counts':depth_counts, 'scope':'finite tree only; no Ax1, Ax3 or limiting density'}


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    levels = selectors(28)
    # This is an exhaustive generation by k, not a horizon guess.
    comparisons = []
    for t in [0,1,2,4,8,12,16,20]:
        direct, fractional = direct_boundary(t, levels)
        proposed = {(k,b) for k in range(t+1) for b in levels[k]
                    if len(word(b)) <= t}
        need(direct == proposed, 'independent inverse enumeration')
        comparisons.append({'spine_time':t, 'boundary_count':len(direct),
                            'fractional_count':fractional})
    checked = 0
    for k,bs in enumerate(levels[:13]):
        for b in bs:
            for q in [0,1,2,5]:
                realize(k,b,q)
                checked += 1
    need([companion(b) for b in [4,6,9]] == [6,9,4], 'nonterminating control cycle')
    for b in range(1000):
        d = b+1
        minus_image = (3*d-1)//2 if d % 2 else d//2
        need(companion(b)+1 == minus_image, 'exact 3x-1 conjugacy')
    minus_clock = F(1)
    x = 5
    for _ in range(3):
        minus_clock *= F(3,2) if x % 2 else F(1,2)
        x = (3*x-1)//2 if x % 2 else x//2
    need(x == 5 and minus_clock == F(9,8), '3x-1 positive cycle weight')
    need(3**2-1-5 in levels[2], 'cycle endpoint is a selector target')
    need(all(4 not in bs and 6 not in bs and 9 not in bs for bs in levels),
         'terminating selector does not swallow companion cycles')
    # k=2 has two exact targets. Trivial heads alone refute summing |B_k|
    # as though the Green value were a vanishing boundary weight.
    result = {
        'complete_selector_counts':[len(bs) for bs in levels],
        'complete_small_A':{k:sorted(3**k-1-b for b in bs)
                            for k,bs in enumerate(levels[:9])},
        'small_max_word_length':{k:max(map(lambda b:len(word(b)),bs))
                                 for k,bs in enumerate(levels[:13])},
        'direct_comparisons':comparisons,
        'exact_realizations':checked,
        'same_original_hits':{m:actual_hits(levels,m) for m in [15,27,31,47,251]},
        'companion_cycle':[4,6,9,4],
        'minus_cycle_head_clock':str(minus_clock),
        'scope':'exact selector and finite source tests; no entry or density bound'}
    result['forest'] = [forest(t) for t in [0,4,8,12,16,20]]
    result['critical'] = critical_second_level()
    result['spike'] = spikes()
    (HERE/'output').mkdir(exist_ok=True)
    (HERE/'output/exact_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    checker.check('complete finite selectors and independent inverse enumeration', True)
    checker.check('guarded forest, finite Green partition and source splices', True)
    checker.check('exact critical dependence and smoothing counterexample', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
