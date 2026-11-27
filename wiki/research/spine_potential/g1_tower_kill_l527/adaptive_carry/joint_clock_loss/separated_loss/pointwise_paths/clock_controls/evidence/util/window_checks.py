"""Exact hypotheses for fixed-window Evertse and controls on its consequence."""

from paths import OUT, SLOW_PATH
from checks import require
import json
import math
from fractions import Fraction

from prefix_lifts import realize



def outside(n):
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def greedy(n):
    remaining = (1 << n)-1
    powers = [1]
    while powers[-1]*3 <= remaining:
        powers.append(powers[-1]*3)
    terms = [1]
    while remaining:
        best = 1
        for p in powers:
            if p > remaining:
                break
            a = (remaining//p).bit_length()-1
            best = max(best, p << a)
        terms.append(best)
        remaining -= best
    return terms


def main():
    saved = json.loads(SLOW_PATH.read_text())
    es = [(e['D'],e['K'],int(e['C'])) for e in saved['sequence']]
    ms = [1]
    ns = [0]
    for d,k,c in es:
        m, rem = divmod(3**d*ms[-1]+c, 1 << k)
        require(rem == 0, 'window_checks: rem == 0')
        ms.append(m)
        ns.append(ns[-1]+k)
    checks = 0
    for r in [1,2,4,8,16,32]:
        for start in [0,1,8,32,64,128,256-r]:
            if start+r > 256:
                continue
            terms = [ms[start]]
            clock = 0
            toll_prod = 1
            for d,k,c in es[start:start+r]:
                terms = [t*3**d for t in terms]+[(1 << clock)*c]
                clock += k
                toll_prod *= c
            total = sum(terms)
            require(len(terms) == r+1 and all(t > 0 for t in terms), 'window_checks: len(terms) == r + 1 and all((t > 0 for t in terms))')
            require(total == (1 << clock)*ms[start+r], 'window_checks: total == (1 << clock) * ms[start + r]')
            require(min((t & -t).bit_length()-1 for t in terms) == 0, 'window_checks: min(((t & -t).bit_length() - 1 for t in terms)) == 0')
            require((total & -total).bit_length()-1 == clock, 'window_checks: (total & -total).bit_length() - 1 == clock')
            require(math.prod(outside(t) for t in terms) == ms[start]*toll_prod, 'window_checks: math.prod((outside(t) for t in terms)) == ms[start] * toll_prod')
            require(max(terms) <= total, 'window_checks: max(terms) <= total')
            require(ms[start+r]*(1 << ns[start+r]) <= (1 << 20)*3**ns[start+r], 'window_checks: ms[start + r] * (1 << ns[start + r]) <= (1 << 20) * 3 ** ns[start + r]')
            checks += 1
    require(checks == 42, 'six fixed window lengths and seven starts each')
    require(3**5 < 2**8, 'window_checks: 3 ** 5 < 2 ** 8')
    require(474*13 > 6006, 'window_checks: 474 * 13 > 6006')

    geometric = realize([(2, 2**(i+3), 1) for i in range(10)])
    clocks = [sum(2**(i+3) for i in range(j)) for j in range(11)]
    require(clocks[10] > 14*clocks[6], 'window_checks: clocks[10] > 14 * clocks[6]')
    geometric = {k:v for k,v in geometric.items() if k not in ['source','terminal']}
    geometric['last_four_clock_ratio'] = str(Fraction(clocks[10],clocks[6]))

    m = Fraction(1)
    total = 0
    for i in range(10):
        k = 2**(i+3)
        m = (3**k*m+1)/(1 << k)
        total += k
        require(m*(1 << total) < 2*3**total, 'window_checks: m * (1 << total) < 2 * 3 ** total')
        require(m.denominator > 1, 'window_checks: m.denominator > 1')
    rational = dict(edges=10, N=total, denominator_bits=m.denominator.bit_length())

    padded = []
    for n in [32,64,128,256,512,1024]:
        terms = greedy(n)
        original = len(terms)
        target = (n.bit_length()-1)**2
        while len(terms) < target:
            x = max(terms)
            terms.remove(x)
            if x % 2 == 0:
                terms.extend([x//2]*2)
            else:
                require(x % 3 == 0, 'window_checks: x % 3 == 0')
                terms.extend([x//3]*3)
        require(sum(terms) == 1 << n and min(terms) == 1, 'window_checks: sum(terms) == 1 << n and min(terms) == 1')
        require(all(t > 0 and outside(t) == 1 for t in terms), 'window_checks: all((t > 0 and outside(t) == 1 for t in terms))')
        padded.append(dict(N=n, original_support=original, padded_support=len(terms),
                           log2_N=n.bit_length()-1))
    out = dict(exact_window_checks=checks, geometric_finite_lift=geometric,
               rational_control=rational, padded_smooth_sums=padded)
    (OUT/'window_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2),flush=True)


if __name__ == '__main__':
    main()
