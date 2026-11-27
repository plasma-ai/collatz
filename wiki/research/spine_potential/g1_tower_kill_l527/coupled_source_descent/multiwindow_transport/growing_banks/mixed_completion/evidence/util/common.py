"""Exact arithmetic and the shared failure protocol for finite word checks."""
from fractions import Fraction
import json
from tools import Checker

CHECKER = Checker(quiet=True)

def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)

def step(x, m=3, eps=1):
    return (m*x+eps)//2 if x%2 else x//2

def valuation(x, p=2):
    need(x != 0, 'finite valuation input')
    k = 0
    while x%p == 0:
        x //= p
        k += 1
    return k

def row(w):
    s = c = 0
    for t, bit in enumerate(w):
        if bit == '1':
            s += 1
            c *= 3
        else:
            c += 1<<t
    return s, c

def trace(x, w):
    xs = [x]
    for b in w:
        need(x%2 == int(b), 'literal whole word')
        x = step(x)
        xs.append(x)
    return xs

def transport_test(D, E, F, K):
    w = '1'*D+'0'+'1'*E+'0'+'1'*F+'0'
    a = '10'*D+'100'+'1'*E+'00'+'1'*(F-1)+'0'
    v = '1'*K+a
    sw,cw = row(w)
    sa,ca = row(a)
    j = D+2
    need(sw == sa and len(a)-len(w) == j, 'full bank price')
    need((1<<j)*cw-ca == 2*3**sw, 'bank offset exactly two')
    return w, v

def first_zero_cell():
    answers=[]
    for D,E,F,K,q in ((2,24351,3,7,13),(3,45065,3,9,37)):
        Y=(1<<D)*(((1<<(E+1))*q-1)//3**D)
        need(((1<<(E+1))*q-1)%3**D==0, 'first complete run integrality')
        n=Y-1
        B=(1<<(D+2))*Y+2
        need(B%3**K==0, 'full extra ternary guard')
        U=(1<<K)*(B//3**K)
        u=U-1
        need(0<u<n, 'strict original descent')
        w,v=transport_test(D,E,F,K)
        need(n<2**len(w), 'zero original source cell')
        xs=trace(n,w)
        us=trace(u,v)
        need(xs[-1]==us[-1], 'same actual endpoint')
        # Only first intersection of these two finite displayed arcs is
        # asserted; no convergence or global noncyclicity is assumed here.
        need(min(xs)>=n, 'original does not descend')
        loc={x:k for k,x in enumerate(xs)}
        first=next((ell,loc[x]) for ell,x in enumerate(us) if x in loc)
        ell,k=first
        need(n<1<<k, 'first entry itself is a zero cell')
        need(k==D+E+3 and ell==K+2*D+E+5, 'predicted first entry')
        prev=xs[k-1]
        peak=max(us[:ell])
        need(peak==6*prev+2, 'sharp sixfold entry excursion')
        price=Fraction(2**(len(v)-len(w)),3**(v.count('1')-w.count('1')))
        need(price==Fraction(2**(K+D+2),3**K)<1, 'full price retained')
        answers.append(dict(D=D,E=E,F=F,K=K,q=q,n_bits=n.bit_length(),
            source_clock=k,donor_clock=ell,price=str(price),
            n_mod_729=n%729,extra_odds=K,original_odds=w.count('1'),
            entry_ratio_log2_floor=(xs[k]//n).bit_length()-1))
    print('THREE_RUN_ZERO_CELL',json.dumps(answers),flush=True)

def entry_check():
    orbits={}
    for n in range(1,1001):
        xs=[n]
        while xs[-1]!=1:
            xs.append(step(xs[-1]))
            need(len(xs)<10000,'declared small actual orbit terminates')
        orbits[n]=xs
    counts=[0,0,0,0]; tight=[0,0,0]
    for n in range(2,1001):
        xs=orbits[n]; loc={x:k for k,x in enumerate(xs)}
        for u in range(1,n):
            if u in loc:
                continue
            us=orbits[u]
            ell,k=next((ell,loc[x]) for ell,x in enumerate(us) if x in loc)
            if k==0 or u>=xs[k-1]:
                continue
            x=xs[k-1]; last=us[ell-1]
            if x%2==0:
                need(x%6==4 and last==(x-1)//3,'unique alternate even entry')
                counts[3]+=1
            else:
                need(last==3*x+1,'unique alternate odd entry')
                r=x%3; bound=(8*x+2,6*x+2,32*x+10)[r]
                peak=max(us[:ell])
                need(peak>=bound,'entry lower bound at every small merger')
                counts[r]+=1; tight[r]+=peak==bound
    need(counts==[141,5372,12,43426], 'complete retained entry census')
    print('ENTRY_CHECK',json.dumps(dict(max_n=1000,odd_residues_then_even=counts,
                                      sharp_odd_residues=tight)),flush=True)
