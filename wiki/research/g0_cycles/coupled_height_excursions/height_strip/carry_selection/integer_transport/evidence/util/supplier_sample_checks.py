"""Exact finite source sets, selected cuts, target counts, and small censuses.

The supplied sources are witnesses, not a complete discovery domain.
Only the explicitly bounded forcing-61/107 census is an absence check.
"""

import collections
from fractions import Fraction as F
import json
from math import gcd
from pathlib import Path

from .cut_spacing import signed_coordinates, check_cut, valuation
from .phase_displacement_checks import legal_count


ASSETS = Path(__file__).resolve().parents[1]/'assets'


def reconstruct(row, need):
    f, start = int(row[0]), int(row[1])
    K, A = row[2:4]
    need(f>0 and f%2==1 and gcd(f,3*start)==1, 'reduced odd forcing input')
    need(K>=4 and K%2==A%2==0, 'even-even input totals')
    x, xs, word = start, [], []
    for _ in range(K):
        xs.append(x)
        top = 3*x+f
        exponent = valuation(top,2)
        word.append(exponent)
        x = top >> exponent
    need(x==start and len(set(xs))==K and all(v>0 and v%2 for v in xs), 'primitive closed ordinary source')
    need(sum(word)==A and min(word)>=1, 'every physical exponent and total')
    t,a = K//2,A//2
    need(3**t < 2**a < 4**t and (2**a-3**t)%f==0, 'entire U conductor and target range')
    p = signed_coordinates(tuple(word),f,xs,need)
    need(all(u.denominator==1 for u in p['U']) and len(set(p['H']))>1, 'all integral U phases and changing height')
    return tuple(word),f,xs,p


def equal_state_cut(xs, f, p):
    groups=collections.defaultdict(list)
    for i in range(len(xs)):
        groups[(p['h'][i],int(p['U'][i]))].append(i)
    has_return=any(len(g)>1 for g in groups.values())
    for group in groups.values():
        for k,i in enumerate(group):
            for j in group[k+1:]:
                gap=abs(xs[j]-xs[i])
                if gap < f*(gap & -gap)*3**valuation(gap,3):
                    return has_return,True
    return has_return,False


def check_cut_samples(need):
    groups=json.loads((ASSETS/'cut_supplier_sources.json').read_text())['groups']
    expected={'conductor_sources':(13230,2525),'trajectory_sources':(2174,3),'critical_sources':(82,82)}
    for name,rows in groups.items():
        seen=set();size=returns=return_cuts=size_returns=size_cuts=real_failures=0
        for row in rows:
            w,f,xs,p=reconstruct(row,need)
            key=(f,min(xs),len(w),sum(w))
            need(key not in seen,'distinct rotation classes within the stated sample')
            seen.add(key)
            above=min(xs)>f
            size+=above
            need(f>1 and all(s.denominator==f for s in p['S']),'full-U samples lack ordinary unit S')
            if row[4] is not None:
                check_cut(w,f,xs,*row[4],need)
            check_cut(w,f,xs,*row[5],need,remove_three=True)
            need(max(xs)>8*min(xs),'integral-U crossing amplitude bound')
            if name=='conductor_sources':
                hr,hc=equal_state_cut(xs,f,p)
                returns+=hr;return_cuts+=hc
                size_returns+=above and hr;size_cuts+=above and hc
                ordered=sorted(xs)
                real_failures+=min(b-a for a,b in zip(ordered,ordered[1:]))>=2*f
        need((len(rows),size)==expected[name],name+': explicit input set and size-qualified subset')
        if name=='conductor_sources':
            need((returns,return_cuts,size_returns,size_cuts,real_failures)==(8155,7952,1958,1772,247),
                 'complete restricted-cut and real-spacing counts on the fixed set')


def accepted_count(alpha, heights, weights, gate):
    """Stream the cyclic legal grammar and partial residues; no word product."""
    t=len(alpha)
    terms=[[c*2**q % gate for q in range(H+1)] for c,H in zip(weights,heights)]
    count=hits=0
    for first in range(heights[0]+1):
        def visit(i, previous, residue):
            nonlocal count,hits
            if i==t:
                if alpha[-1]+first-previous>=1:
                    count+=1
                    hits+=residue==0
                return
            for q in range(max(0,previous+1-alpha[i-1]),heights[i]+1):
                visit(i+1,q,(residue+terms[i][q])%gate)
        visit(1,first,terms[0][first])
    return count,hits


def check_selection_samples(need):
    rows=json.loads((ASSETS/'target_selection_sources.json').read_text())['sources']
    total=hits=empty=0
    for row in rows:
        w,f,xs,p=reconstruct(row,need)
        t=p['t'];H=p['H'][:t];alpha=p['alpha']
        gate=p['D']//f
        need(gate>1,'nontrivial actual-forcing target gate')
        need(sum(p['U'][i]*p['U'][i+1]<0 for i in range(t))==1,'selected source has one U sign switch')
        weights=[];prefix=0
        for i,a in enumerate(alpha):
            weights.append(3**(t-1-i)*2**prefix);prefix+=a
        T,n=accepted_count(alpha,H,weights,gate)
        need(T==legal_count(alpha,H) and T<=20000,'cyclic residue enumeration matches independent grammar count')
        if n==0:
            need(min(xs)<f,'all four empty small cells fail the size condition')
        total+=T;hits+=n;empty+=n==0
    need((len(rows),total,hits,empty)==(2538,23781604,2407751,4),'complete finite target selection counts')


def small_census(need):
    for forcing,expected in [(61,[(1,1,6),(61,1,2)]),(107,[(107,1,2)])]:
        horizon=28
        bound=1
        exponents=[(3**k).bit_length() for k in range(1,horizon+1)]
        while not all((3*bound+forcing)**k < 2**a*bound**k
                      for k,a in enumerate(exponents,1)):
            bound*=2
        need(all((3*bound+forcing)**k < 2**a*bound**k for k,a in enumerate(exponents,1)),
             'exact product bound excludes every minimum at or above the search limit')
        cycles=[]
        for start in range(1,bound,2):
            x=start;total=0
            for length in range(1,horizon+1):
                top=3*x+forcing;e=valuation(top,2);total+=e;x=top>>e
                if x<start:
                    break
                if x==start:
                    cycles.append((start,length,total));break
        need(cycles==expected,'complete small-forcing census counts every period-one cycle as fixed')


def check_supplier_samples(need):
    check_cut_samples(need)
    check_selection_samples(need)
    small_census(need)
