"""Actual dimension-two prefix-center forms with primitive target heights."""

from checks import require
from paths import OUT, ROOT, SHARED
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from two_place_tests import ASSET, log2rat, replay

HERE = OUT
UTIL = SHARED
sys.path.append(str(UTIL))
from chain import chain, realizer, word_from_blocks


def point_tests():
    data = json.loads(ASSET.read_text())
    ms, ns, ss, bs, us, ts, xs = replay(data)
    reports = []
    for j in [8, 32, 128]:
        y, z = (1 << ns[j])*ms[j], 3**ss[j]
        require(math.gcd(y, z) == 1, 'prefix_forms: math.gcd(y, z) == 1')
        hp = math.log2(y)
        for e in [0, 1, j//4, j//2, j-1, j, j+1, 2*j]:
            center = us[e]
            q, p = center.denominator, center.numerator
            require(math.gcd(q, p) == 1, 'prefix_forms: math.gcd(q, p) == 1')
            value = q*y-p*z
            normalized_s_product = Fraction(abs(value), q*(1 << ns[j]))/max(Fraction(1), center)
            expected = abs(center-us[j])*Fraction(3**ss[j], 1 << ns[j])/max(Fraction(1), center)
            require(normalized_s_product == expected, 'prefix_forms: normalized_s_product == expected')
            require((value == 0) == (e == j), 'prefix_forms: (value == 0) == (e == j)')
            reports.append(dict(j=j, e=e, point_height=hp,
                                target_height=math.log2(max(q,p)),
                                target_to_point=math.log2(max(q,p))/hp,
                                proximity_surplus_per_height=None if value == 0 else -log2rat(expected)/hp,
                                zero=value == 0))
    return reports


def actual_word_tests():
    reports = []
    for kind in ['regular', 'burst']:
        for size in [8, 32]:
            depths = list(range(8, 9+size)) if kind == 'regular' else [10+6*i for i in range(size+1)]
            stretches = [[0]]*size if kind == 'regular' else [[0]+[1,1,0]*((depths[i+1]-1)//3) for i in range(size)]
            word = word_from_blocks(depths, stretches+[[0]])
            seed = realizer(word)
            source = (seed+1) >> depths[0]
            row = chain(depths, stretches, source)
            n = s = 0
            u = Fraction(source)
            largest_tail_ratio = Fraction(1)
            us, ts = [u], []
            for i,(d,k,c) in enumerate(zip(row['Dl'],row['Kl'],row['A'])):
                t = Fraction((1 << n)*c, 3**(s+d))
                n += k
                s += d
                nxt = Fraction((1 << n)*row['banks'][i+1], 3**s)
                require(nxt == u+t, 'prefix_forms: nxt == u+t')
                require(c**1000 <= 1 << (951*k), 'prefix_forms: c**1000 <= 1 << (951*k)')
                us.append(nxt)
                ts.append(t)
                u = nxt
            largest_tail_ratio = max((us[-1]-us[i])/t for i,t in enumerate(ts))
            reports.append(dict(kind=kind, edges=size, source_bits=source.bit_length(),
                                N=n, S=s, source_charged=True,
                                max_log2_tail_to_first=log2rat(largest_tail_ratio),
                                real_increment_positive=(us[-1]>us[0]),
                                log2_relative_real_increment=log2rat((us[-1]-us[0])/us[0])))
    # Seed seven is a genuine ordinary source with its two complete stretches.
    banks=[1]
    for d,k,c in [(3,2,1),(2,7,65)]:
        v,r=divmod(3**d*banks[-1]+c,1 << k)
        require(r == 0, 'prefix_forms: r == 0')
        banks.append(v)
    require(banks == [1,7,1], 'prefix_forms: banks == [1,7,1]')
    reports.append(dict(kind='seed_seven', banks=banks, N=9, S=5,
                        note='Bounded-depth control; not a growing-clock path.'))
    return reports


if __name__ == '__main__':
    out=dict(prefix_forms=point_tests(), actual_words=actual_word_tests())
    (HERE/'prefix_form_results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))
