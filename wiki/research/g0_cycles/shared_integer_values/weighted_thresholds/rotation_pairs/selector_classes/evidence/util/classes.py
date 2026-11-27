"""Exact finite remainder for the at-most-three-descent pair selector.

The proof in the owning claim proof reduces any counterexample to the 33 cells
computed below; no source-size cutoff or random sample is used here.
The infinite tail consumes the same L328 premise as L10341.
"""
from fractions import Fraction as F
from math import gcd
from collections import Counter
import json


def need(ok, message):
    if not ok:
        raise ValueError(message)


def core(n):
    n=abs(n)
    need(n>0,'nonzero difference')
    n//=n & -n
    while n%3==0:
        n//=3
    return n


def cells():
    result=[]
    for k in range(3,1024):
        for e in range(max((3**k).bit_length(),k+1),2*k):
            d=2**e-3**k
            z=(F(k*2**e,3*d)+1)/2
            if (1<<(25*(k-3)))*z.denominator**129 >= z.numerator**129:
                break
            result.append((k,e))
    need(len(result)==33 and max(k for k,e in result)==41,'finite cell reduction')
    need(25*1024>1107+1935*11,'dyadic-tail base')
    need(25*1024>1935,'dyadic-tail increment')
    need(3**5<2**8,'rational logarithm upper bound')
    return result


def numerators(w,k,e):
    n,p=0,0
    for j,x in enumerate(w):
        n+=3**(k-1-j)*2**p
        p+=x
    d=2**e-3**k
    ns=[n]
    for x in w:
        n,rem=divmod(3*n+d,2**x)
        need(rem==0,'integer affine numerator')
        ns.append(n)
    need(ns[-1]==ns[0],'exact cycle')
    return d,ns[:-1]


def check():
    counts=Counter()
    reports=[]
    failures=[]
    nonadjacent_example=None
    worst=F(0)
    worst_word=None
    grid=cells()
    for k,e in grid:
        local=Counter()
        for a in range(k-2):
            for b in range(k-2-a):
                c=k-3-a-b
                for ee in range(2,e-k):
                    for ff in range(2,e-k+2-ee):
                        gg=e-k+3-ee-ff
                        need(gg>=2,'positive descent composition')
                        local['rooted_tuples']+=1
                        # With three descents a proper power must be a cube
                        # of one ascent-plus-descent block.
                        if a==b==c and ee==ff==gg:
                            local['proper_power']+=1
                            continue
                        w=[1]*a+[ee]+[1]*b+[ff]+[1]*c+[gg]
                        need(len(w)==k and sum(w)==e,'composition')
                        d,ns=numerators(w,k,e)
                        if min(ns)<=d:
                            local['vertex_at_most_one']+=1
                            continue
                        local['qualified']+=1
                        need(len(set(ns))==k,'primitive distinct vertices')
                        # Every pair is tested if needed. Try ascending
                        # adjacent pairs first to measure this shortcut.
                        found=None
                        for i,x in enumerate(w):
                            if x==1:
                                cc=core(ns[(i+1)%k]-ns[i])
                                if cc<d:
                                    found=(i,(i+1)%k,cc)
                                    break
                        if found is not None:
                            local['ascending_adjacent_certificate']+=1
                            continue
                        local['requires_other_pair']+=1
                        best_pair=None
                        best=None
                        for i in range(k):
                            for j in range(i):
                                cc=core(ns[i]-ns[j])
                                if best is None or cc<best:
                                    best,best_pair=cc,(i,j)
                        need(best is not None,'nonempty pair set')
                        if best>=d:
                            failures.append({'word':w,'D':d,'min_core':best})
                            raise ValueError('selector counterexample '+str(failures[-1]))
                        rat=F(best,d)
                        if rat>worst:
                            worst,worst_word=rat,w
                        if nonadjacent_example is None:
                            nonadjacent_example={'word':w,'pair':best_pair,'core_ratio':str(rat)}
        expected=(k-1)*(k-2)//2 * (e-k-1)*(e-k-2)//2
        need(local['rooted_tuples']==expected,'complete product of compositions')
        counts.update(local)
        reports.append({'K':k,'E':e,**local})
    need(counts['qualified']==counts['ascending_adjacent_certificate']+counts['requires_other_pair'],
         'every eligible word has a certificate')
    lower=Counter()
    for k,e in grid:
        words=[([1]*(k-1)+[e-k+1],1)]
        for a in range(k-1):
            b=k-2-a
            for ee in range(2,e-k+1):
                ff=e-k+2-ee
                need(ff>=2,'second descent')
                if a==b and ee==ff:
                    lower['proper_power']+=1
                    continue
                words.append(([1]*a+[ee]+[1]*b+[ff],2))
        for w,m in words:
            lower['rooted_tuples']+=1
            dd,ns=numerators(w,k,e)
            if min(ns)<=dd:
                lower['vertex_at_most_one']+=1
                continue
            lower['qualified_'+str(m)]+=1
            need(len(set(ns))==k,'primitive one/two-descent word')
            need(any(core(ns[i]-ns[j])<dd for i in range(k) for j in range(i)),
                 'one/two-descent selector counterexample '+str(w))
    need(lower['rooted_tuples']+lower['proper_power']==sum(1+(k-1)*(e-k-1) for k,e in grid),'complete lower-descent domain')
    need(counts['rooted_tuples']==419291 and counts['qualified']==415233 and counts['requires_other_pair']==21,
         'stated three-descent coverage')
    need(lower['qualified_1']==22 and lower['qualified_2']==3960,'stated lower-descent coverage')
    return {'three_descent_counts':dict(counts),'lower_descent_counts':dict(lower),'cells':reports,
            'worst_min_core_among_nonadjacent_cases':str(worst),
            'worst_word':worst_word,'nonadjacent_example':nonadjacent_example,
            'failures':failures}


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
