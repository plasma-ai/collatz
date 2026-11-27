"""First tests of repaired cross-level, dip and recurrence mechanisms."""
import json
import random
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path

from .content import word_data, content_test, signed_budget, dip_test, require


def summaries(row):
    return {k: (v.bit_length() if isinstance(v, int) and abs(v).bit_length() > 80 else v)
            for k, v in row.items() if k not in ('u', 'v', 'X')}


def retained_content():
    from . import fixtures as old
    result = {}
    for selector in ('de_bruijn', 'thue_morse'):
        stages = old.growing.make_slow(34**2+40, selector)
        rows = json.loads((Path(__file__).resolve().parents[1] / 'assets/crosslevel_slow.json').read_text())[selector]
        out = []
        for row in rows:
            j, mid, end = row['start'], row['mid'], row['end']
            u = ''.join(x[3] for x in stages[j:mid])
            v = ''.join(x[3] for x in stages[mid:end])
            got = content_test(u, v)
            out.append(dict(start=j, mid=mid, end=end, **summaries(got)))
        result[selector] = out
    params = old.contact.prefix_test(4)['parameters']
    stages = [old.growing.local_stage([j+8,j+9,j+10,j+8+c], e)
              for j, (c,e) in enumerate(params)]
    rows = json.loads((Path(__file__).resolve().parents[1] / 'assets/crosslevel_distinct.json').read_text())['distinct_tail']
    out = []
    for row in rows:
        j, mid, end = row['start'], row['mid'], row['end']
        got = content_test(''.join(x[3] for x in stages[j:mid]),
                           ''.join(x[3] for x in stages[mid:end]))
        out.append(dict(start=j, mid=mid, end=end, **summaries(got)))
    result['distinct_tail'] = out
    return result


def split_test():
    # The putative logarithmic bound on common multiplier gcds is tested
    # without a content hypothesis, over every cut of the chosen windows.
    rng = random.Random(4302)
    tape = ''.join(rng.choice(('10', '110', '1110')) for _ in range(120))
    best = None
    count = equal = 0
    for t in range(0, len(tape)-80, 7):
        for s in range(t+2, min(t+241, len(tape))):
            for mid in range(t+1, s):
                u, v = tape[t:mid], tape[mid:s]
                if '1' not in u or '1' not in v:
                    continue
                au = 3**u.count('1') - 2**len(u)
                av = 3**v.count('1') - 2**len(v)
                D = gcd(au, av)
                count += 1
                eq = len(u) == len(v) and u.count('1') == v.count('1')
                equal += eq
                if best is None or D > best['D']:
                    best = dict(t=t, mid=mid, s=s, D=D, bits=D.bit_length(),
                                equal_counts=eq, content=summaries(content_test(u,v)))
    return dict(splits=count, equal_count_splits=equal, largest=best)


def balanced_word(O, L):
    # O ones, with every prefix count differing from i*O/L by less than 1.
    return ''.join('1' if (i+1)*O//L > i*O//L else '0' for i in range(L))


def balanced_dips():
    rows = []
    for O in (12, 53, 306, 15601):
        L = (3**O).bit_length()-1
        w = balanced_word(O,L)
        a,b,e,A,g,k,n = word_data(w)
        Z = F(e,A)
        # Choose a prefix that makes Y_t comparable to Z, hence pays <=1
        # bit of ancestry. The future immediately mismatches the period.
        m = 1
        while True:
            ap,bp,ep,*_ = word_data('1110'*(m+1))
            if F(ap+ep,bp) > Z:
                break
            m += 1
        prefix = '1110'*m
        after = ('1' if w[0]=='0' else '0')+'11010'
        row = signed_budget(prefix+w+after,len(prefix),len(prefix)+L)
        dp = dip_test(prefix,w)
        require(dp is not None, 'planted near-balance')
        ap,bp,ep,*_ = word_data(prefix)
        Y=F(ap+ep,bp)
        tau = F(Y+Z, 1+Z)
        require(1 <= tau <= 2, 'small ancestry cost')
        rows.append(dict(O=O,L=L,prefix_m=m,Yt_log=log2(Y),Z_log=log2(Z),
                         g=g,log_tau=log2(tau),surplus=row['surplus'],
                         local_surplus=row['surplus']+log2(tau),
                         dip_j=dp['j'],dip_value_log=log2(F(dp['Yj'])),
                         dip_bound_log=log2(F(dp['bound']))))
    return rows


def critical_mechanical():
    # Integer comparison computes floor(t/log2 3) exactly: 3^k <= 2^t.
    # No uncertain rounding of the mechanical word is used.
    tmax=800
    k=0
    pow3=1
    bits=[]
    P=F(1)
    Y=F(1)
    zeros=0
    worst=F(0)
    rows=[]
    zinitial=100
    real=F(zinitial)
    for t in range(tmax):
        next_k=k
        while pow3*3 <= 2**(t+1):
            next_k+=1
            pow3*=3
        bit='1' if next_k>k else '0'
        k=next_k
        bits.append(bit)
        if bit=='1':
            Y*=F(3,2)
            real*=F(3,2)
        else:
            Y=(Y+1)/2
            real=(real+1)/2
            zeros+=1
        P=F(pow3,2**(t+1))
        require(F(1,3)<P<=1,'critical product range')
        # Stronger than the crude ratio-three estimate: after a zero,
        # P_(i+1) > 1/3 and each summand contributes <3/2.
        require(real <= zinitial+F(3,2)*zeros,'integer packing bound')
        if t+1 in (100,200,400,800):
            rows.append(dict(t=t+1,zeros=zeros,real_value=float(real),
                             prefix_max_bound=float(zinitial+F(3,2)*zeros)))
    return dict(depth_max=max(map(len,''.join(bits).split('0'))),rows=rows,
                asymptotic_bound=1.5*(1-1/log2(3)))
