"""First tests of valid-word-preserving gamma carries in a fixed depth chart.

The exact local obstruction is proved separately in L12277. Enumeration
tests its scope and tests the global, dense-support repair; it is not coverage.
"""
from arithmetic import OUTPUT
from pathlib import Path
from collections import defaultdict
from math import gcd
import itertools
import json
import sys

HERE = Path(__file__).resolve().parent
from arithmetic import field, gamma, require, controls
from depth_audit import depths, words, S


def pair(data, other):
    D, n = data['D'], data['n']
    diffs = [a-b for a,b in zip(data['theta_numerator'], other['theta_numerator'])]
    require(all(x % D == 0 for x in diffs), 'equal scalar residue gives full integral carry')
    q = [x // D for x in diffs]
    require(gamma(data, q) == [a-b for a,b in zip(data['f'], other['f'])],
            'exact valid-word carry identity')
    require(any(q), 'distinct depth words')
    shift = data['shift']
    adjacent_zero = any(q[i] == q[(i-shift) % n] == 0 for i in range(n))
    require(not adjacent_zero, 'two consecutive zero carries force identical valid word')
    support = sum(x != 0 for x in q)
    require(2*support >= n, 'valid-word carry support bound')
    require(support == n, 'a zero coordinate and native valuation force identical word')
    same_sign = all(x >= 0 for x in q) or all(x <= 0 for x in q)
    roots = [data['theta_numerator'][0] // D, other['theta_numerator'][0] // D]
    return dict(word=data['word'], other_word=other['word'], D=D,
                Q=q, f=data['f'], other_f=other['f'], support=support,
                same_sign=same_sign, floor_roots=roots,
                comparable=(all(a>=b for a,b in zip(data['f'],other['f']))
                            or all(a<=b for a,b in zip(data['f'],other['f']))),
                max_Q_bits=max(abs(x).bit_length() for x in q))


def main():
    out = dict(domain='2 <= K <= 8; K < A <= 2K+1; gcd(A,K)=1; 2^A>3^K',
               words=0, pairs=0, equal_residue_classes=0, collisions=[],
               mixed_sign_examples=[], zero_coordinate_examples=[],
               local_move_checks=0, native_controls=[])
    # Local admissible pairs v=2^b, w=v/2^a satisfy v+mu*w invariant.
    # Search exact positive dyadic data, allowing negative powers and offsets.
    for mu in (3, 5):
        by_sum = defaultdict(list)
        from fractions import Fraction
        for a in range(1, 13):
            for b in range(-12, 13):
                v = Fraction(2) ** b
                w = v / 2**a
                by_sum[v + mu*w].append((a,b))
                out['local_move_checks'] += 1
        require(all(len(rows) == 1 for rows in by_sum.values()),
                'local dyadic invariant injectivity')
    for K in range(2, 9):
        for A in range(K+1, 2*K+2):
            if gcd(A,K) != 1 or 2**A <= 3**K:
                continue
            seen_words = set()
            groups = defaultdict(list)
            D = 2**A - 3**K
            for raw in words(A,K):
                w, _ = depths(raw)
                if w in seen_words:
                    continue
                seen_words.add(w)
                data = field(w,3,1,2)
                groups[S(w) % D].append(data)
                out['words'] += 1
            for values in groups.values():
                if len(values) < 2:
                    continue
                out['equal_residue_classes'] += 1
                for data, other in itertools.combinations(values,2):
                    rec = pair(data, other)
                    out['pairs'] += 1
                    if len(out['collisions']) < 12:
                        out['collisions'].append(rec)
                    if not rec['same_sign'] and len(out['mixed_sign_examples']) < 8:
                        out['mixed_sign_examples'].append(rec)
                    if rec['support'] < K and len(out['zero_coordinate_examples']) < 8:
                        out['zero_coordinate_examples'].append(rec)
            print('TOTAL', K,A, 'words', len(seen_words), 'cumulative pairs',out['pairs'],flush=True)
    # Any integral native control can reach a nonzero norm-one terminal carry.
    for name,w,mu,c in controls():
        if gcd(len(w),sum(w)) != 1:
            continue
        data = field(w,mu,c,2)
        D = data['D']
        require(all(x % D == 0 for x in data['theta_numerator']), 'actual ordinary source')
        theta = [x//D for x in data['theta_numerator']]
        q = theta[:]
        q[0] -= 1
        rem = [a-b for a,b in zip(data['f'],gamma(data,q))]
        one = [1] + [0]*(data['n']-1)
        require(rem == gamma(data,one), 'exact nonzero terminal quotient one')
        out['native_controls'].append(dict(name=name, word=data['word'], mu=mu,c=c,
                                          D=D,Q=q,F=rem))
    (OUTPUT/'pattern_carries.json').write_text(json.dumps(out,indent=2)+'\n')
    print('DONE',out['words'],out['pairs'],out['equal_residue_classes'],
          'mixed signs',len(out['mixed_sign_examples']),
          'some zeros',len(out['zero_coordinate_examples']), flush=True)


if __name__ == '__main__':
    main()
