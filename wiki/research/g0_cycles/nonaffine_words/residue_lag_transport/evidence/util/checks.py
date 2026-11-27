"""Exact word, forcing, spacing and finite-floor checks.

This is author evidence, not independent verification. Each check below
tests the stated finite domain. The written argument carries universal claims.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import random
import sys

ROOT = Path(__file__).resolve().parents[7]
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/nonaffine_words/positive_convolution/evidence/util'))
from convolution import (Cone, canonical, compositions, conductor, corrections,
                         literal, numerator, orbit, prefixes, primitive)

OUT = Path(__file__).resolve().parents[1] / 'output'


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def oddstep(x, m=3, d=1):
    z = m*x+d
    require(z != 0, 'nonzero step')
    e = (abs(z) & -abs(z)).bit_length()-1
    return z // 2**e, e


def necklaces(k, a):
    return sorted({canonical(w) for w in compositions(a, k)
                   if len(primitive(w)) == k})


def universal_guard_counterexample():
    w = (1, 2, 1, 2, 2)
    X = orbit(w)
    require(min(abs(x-y) for x in X for y in X if x != y) > 2,
            'source itself satisfies spacing two')
    other = [(f, max(orbit(f))) for f in necklaces(5, 8) if f != w]
    require(len(other) == 6, 'whole count cell')
    require(all(y > max(X)+2 for f,y in other), 'all targets miss guard')
    return dict(word=w, source=[str(x) for x in X], guard_ceiling=str(max(X)+2),
                other_targets=[dict(word=f, maximum=str(y)) for f,y in other])


def averaging(w, h, m=3, d=1):
    """w is over {1,1+2h}. Return exact midpoint word and convex values."""
    k = len(w)
    require(set(w) <= {1, 1+2*h}, 'two-letter input')
    X = orbit(w, m, d)
    t = 2**(1+h)
    # Target label j is anchored between source j-1 and j.
    Y = tuple((2**w[j-1]*X[j]+t*X[j-1])/(2**w[j-1]+t)
              for j in range(k))
    f = tuple((w[j-1]+w[j])//2 for j in range(k))
    require(Y == orbit(f, m, d), 'literal target fixed points')
    for j in range(k):
        require(m*Y[j]+d == 2**f[j]*Y[(j+1) % k], 'target row')
    if len(set(X)) > 1:
        require(min(X) < min(Y) and max(Y) < max(X), 'strict convex extrema')
    return f, X, Y


def two_letter_tests():
    counts = dict(words=0, guarded=0, unguarded_admitted=0,
                  unguarded_failures=0, exact_rows=0)
    first_fail = None
    for h in range(1, 9):
        O = 1+2**h
        for k in range(2, 11):
            for w in product((1, 1+2*h), repeat=k):
                if canonical(w) != w or len(primitive(w)) != k:
                    continue
                D = conductor(w)
                if D <= 0:
                    continue
                f, X, Y = averaging(w, h)
                counts['words'] += 1
                counts['exact_rows'] += k
                q = X[0].denominator
                div = all(q % y.denominator == 0 for y in Y)
                guard = gcd(O, D) == 1
                require(gcd(O, D) == gcd(O, 2**k-3**k), 'count-only guard')
                if guard:
                    require(div, 'whole conductor transfer under count guard')
                    counts['guarded'] += 1
                elif div:
                    counts['unguarded_admitted'] += 1
                else:
                    counts['unguarded_failures'] += 1
                    if first_fail is None:
                        first_fail = dict(h=h, word=w, target=f, O=O, D=D,
                                          source_q=q, target_q=Y[0].denominator,
                                          source=[str(x) for x in X],
                                          output=[str(y) for y in Y])
    controls = []
    for name,m,d,w,h in [
        ('minus fixed',3,-1,(1,),1),
        ('negative fixed',3,1,(1,),1),
        ('five cycle 17',5,1,(1,3,3),1),
        ('five cycle 13',5,1,(1,1,5),2),
        ('native 11',3,11,(1,5),2),
        ('prime source',3,1,(1,)*12+(2,3,7),1),
        ('minus 5',3,-1,(1,2),1),
        ('minus 17',3,-1,(1,1,1,2,1,1,4),1),
        ('negative 5',3,1,(1,2),1),
        ('negative 17',3,1,(1,1,1,2,1,1,4),1),
    ]:
        if not set(w) <= {1,1+2*h}:
            controls.append(dict(name=name, in_domain=False))
            continue
        f,X,Y=averaging(w,h,m,d)
        controls.append(dict(name=name, in_domain=True, word=w,target=f,
                             source=[str(x) for x in X], output=[str(y) for y in Y],
                             integral=all(y.denominator==1 for y in Y)))
    return dict(counts=counts, first_unguarded_failure=first_fail, controls=controls)


def exact_lower_period_bound():
    # This uses only the already checked finite floor, not logarithmic estimates.
    B=330750
    rows=[]
    for k in range(1,1637):
        a=(3**k).bit_length()
        excluded=(3*B+1)**k < 2**a*B**k
        rows.append(excluded)
        if not excluded:
            return dict(first_unexcluded=k, A=a, all_earlier_excluded=all(rows[:-1]),
                        floor=B)
    raise ArithmeticError('expected first rational window')


def negative_cell():
    ws=necklaces(7,11)
    admitted=[w for w in ws if all(x.denominator==1 for x in orbit(w,3,-1))]
    require(len(ws)==30 and admitted==[(1,1,1,2,1,1,4)], 'complete minus cell')
    return dict(words=len(ws), admitted=admitted, D=conductor(admitted[0]),
                values=[str(x) for x in orbit(admitted[0],3,-1)])


def twisted_first_test():
    # R_n means literal odd steps to 1 within n. Test the proposed n+1 bound.
    first=None
    def stopping(x,cap=10000):
        for n in range(cap):
            if x==1: return n
            x,e=oddstep(x)
        return None
    for x in range(1,200,2):
        for y in range(1,200,2):
            z=3*x*y+x+y
            tx,ty=oddstep(x)[0],oddstep(y)[0]
            require(oddstep(z)[0]==tx*ty,'twisted one-step')
            nx,ny,nz=stopping(x),stopping(y),stopping(z)
            if nz>max(nx,ny)+1 and first is None:
                first=dict(x=x,y=y,z=z,steps_x=nx,steps_y=ny,steps_z=nz)
    require(first is not None,'claimed uniform extra-one closure is false')
    return first


def native_barycentre_transports():
    # A general positive convolution can be built without a supplied target:
    # a constant-odd-mass two-block source has its literal half word as output.
    # This check targets the exact sufficient transfer, not its converse.
    bank=json.loads((ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/assets/plus_sources.json').read_text())
    rows=[]
    for row in bank:
        w=tuple(row['word']); d=row['d']; k=len(w); a=sum(w)
        if k>18:
            continue
        X=orbit(w,3,d)
        require(all(x.denominator==1 for x in X),'native input admission')
        # Identity carry rows are a baseline; the nonidentity rows are from the
        # two-letter mechanism when applicable, not a search through target cycles.
        ones=sorted(set(w))
        if len(ones)!=2 or ones[0]!=1 or ones[1]%2!=1:
            continue
        h=(ones[1]-1)//2
        f,XX,Y=averaging(w,h,3,d)
        guard=gcd(1+2**h,conductor(w))==1
        if guard:
            require(all(y.denominator==1 for y in Y),'native non-dyadic admission')
        rows.append(dict(d=d,word=w,target=f,guard=guard,integral=all(y.denominator==1 for y in Y)))
    return dict(bank_size=len(bank), two_letter_rows=rows)


def main():
    report={}
    for name,fn in [('universal_guard',universal_guard_counterexample),
                    ('period_bound',exact_lower_period_bound),
                    ('negative_cell',negative_cell),
                    ('twisted_closure',twisted_first_test),
                    ('two_letter',two_letter_tests),
                    ('native',native_barycentre_transports)]:
        report[name]=fn()
        print(name, json.dumps(report[name]), flush=True)
        (OUT/'checks.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
