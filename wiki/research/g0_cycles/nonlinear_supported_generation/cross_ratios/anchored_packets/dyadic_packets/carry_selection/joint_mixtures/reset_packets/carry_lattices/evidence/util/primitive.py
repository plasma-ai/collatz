"""Exact primitive conductor reduction and simultaneous carry selection."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, comb
from pathlib import Path
import json

import arithmetic as a
need = a.need


def determinant(A):
    A = [[F(t) for t in r] for r in A]
    d = F(1)
    for j in range(len(A)):
        p = next((i for i in range(j, len(A)) if A[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            A[j], A[p] = A[p], A[j]
            d = -d
        t = A[j][j]
        d *= t
        for i in range(j + 1, len(A)):
            u = A[i][j] / t
            A[i] = [x - u*y for x, y in zip(A[i], A[j])]
    return d


def matrix(w, cut, phases):
    return [[1]*len(phases),
            [2**a.clock_sum(w, p, cut) for p in phases],
            [a.carry(a.block(w, p, 0, cut)) for p in phases],
            [2**a.clock_sum(w, p, cut)*a.carry(a.block(w, p, cut, len(w))) for p in phases]]


def inverse_integer(M):
    columns = [a.solve(M, [int(i == j) for i in range(len(M))]) for j in range(len(M))]
    if any(c is None for c in columns):
        return None
    q = lcm(*(t.denominator for c in columns for t in c))
    return q, [[int(columns[j][i]*q) for j in range(len(M))] for i in range(len(M))]


def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def reduction(w, cut, phases):
    D, d = a.disc(w), a.cls(w)
    G = abs(D)//d
    M = matrix(w, cut, phases)
    N = [r[:] for r in M]
    N[-1] = [(v + 3**(len(w)-cut)*u)//G for v, u in zip(M[-1], M[-2])]
    need(all(v + 3**(len(w)-cut)*u == G*t for v, u, t in zip(M[-1], M[-2], N[-1])), "primitive row exact divisibility")
    need(determinant(M) == G*determinant(N), "exact determinant factor")
    xs = a.orbit(w)
    need(N[-1] == [int(xs[p]*d)*(1 if D > 0 else -1) for p in phases], "primitive carry row equals native phases")
    return dict(w=w, cut=cut, phases=phases, D=D, source_class=d, G=G, M=M, N=N,
                det_M=determinant(M), det_N=determinant(N), factors_N=factor(abs(int(determinant(N)))))


def candidates(w):
    n,A = len(w),sum(w)
    D = a.disc(w)
    out = []
    for v in a.compositions(n,A):
        Cs = [a.carry(v[p:]+v[:p]) for p in range(n)]
        out.append(dict(v=v,C=Cs[0],peak=max(Cs) if D>0 else min(Cs),cls=abs(D)//gcd(abs(D),Cs[0])))
    need(len(out) == comb(A-1,n-1), "composition count")
    return out


def plane(w, cut, phases, words=None):
    if words is None:
        words = candidates(w)
    inv = inverse_integer(matrix(w, cut, phases))
    if inv is None:
        return None
    den,mat = inv
    D,d = a.disc(w),a.cls(w)
    primes = factor(abs(D))
    source_peak = max(a.carry(w[p:]+w[:p]) for p in range(len(w)))
    counts = dict(words=len(words),positive=0,positive_peak=0,coefficient_paid_peak=0,value_paid_peak=0)
    extra, separate = [], {p:[] for p in primes}
    paid = []
    for word in words:
        v = word['v']
        B = sum(v[:cut])
        b = [1,2**B,a.carry(v[:cut]),2**B*a.carry(v[cut:])]
        nums = [sum(t*u for t,u in zip(r,b)) for r in mat]
        if min(nums) <= 0:
            continue
        need(sum(nums) == den, "exact normalized weights")
        counts['positive'] += 1
        if word['peak'] >= source_peak:
            continue
        counts['positive_peak'] += 1
        Q = den//gcd(den,*nums)
        rec = dict(v=v,alpha=[F(t,den) for t in nums],Q=Q,cls=word['cls'],peak=F(word['peak'],D))
        for p in primes:
            if Q%p:
                separate[p].append(rec)
        if gcd(Q,abs(D)) == 1:
            counts['coefficient_paid_peak'] += 1
            paid.append(rec)
        if d%word['cls'] == 0:
            counts['value_paid_peak'] += 1
            if gcd(Q,abs(D)) != 1:
                extra.append(rec)
    return dict(w=w,cut=cut,phases=phases,counts=counts,separate_counts={p:len(v) for p,v in separate.items()},
                separate_examples={p:v[:1] for p,v in separate.items()},extra_value_payments=extra[:5],paid=paid[:5])


def search_primewise(w):
    words = candidates(w)
    tested=0
    for cut in range(1,len(w)):
        for phases in combinations(range(len(w)),4):
            out=plane(w,cut,phases,words)
            tested+=1
            if out and out['counts']['coefficient_paid_peak'] == 0 and all(out['separate_counts'].values()):
                return dict(tested=tested,witness=out)
    return dict(tested=tested,witness=None)


def joint_payment_failure():
    w=tuple(map(int,'11111211212321115'));cut=8;phases=(0,1,4,10)
    r=reduction(w,cut,phases);D=r['D'];G=r['G'];xs=a.orbit(w,k=5)
    need(min(xs)==187 and max(xs)==2773,'native source extrema')
    need(gcd(abs(int(r['det_N'])),D)==1,'primitive matrix has no extra conductor obstruction')
    records=[]
    for s in ('11112131222121114','12121222121212212'):
        v=tuple(map(int,s));B=sum(v[:cut]);rhs=[1,2**B,a.carry(v[:cut]),2**B*a.carry(v[cut:])]
        alpha=a.solve(r['M'],rhs);Q=lcm(*(x.denominator for x in alpha));ys=a.orbit(v,k=5)
        need(min(alpha)>0 and sum(alpha)==1,'positive local-prime witnesses')
        need(sum(t*xs[i] for i,t in zip(phases,alpha))==ys[0],'local-prime exact closed boundary')
        need(max(ys)<max(xs),'local-prime complete peaks')
        records.append(dict(v=v,alpha=alpha,Q=Q,unpaid=gcd(Q,D),C=a.carry(v),target_class=a.cls(v),maximum=max(ys)))
    need([r['unpaid'] for r in records]==[71,14303],'different targets pay complementary conductor primes')
    # Recheck the already retained native cycle obstruction at this source M.
    vertices=set(range(1,2773,2));done=set();cycles=[]
    for start in sorted(vertices):
        z=start;seq=[];seen={}
        while z in vertices and z not in seen and z not in done:
            seen[z]=len(seq);seq.append(z);top=3*z+5;z=top//(top&-top)
        if z in seen:cycles.append(seq[seen[z]:])
        done.update(seq)
    need(done==vertices and sorted(max(c) for c in cycles)==[1,5,37,49],'complete retained native graph')
    # Pay all primes first, with one extra donor. Its first block is literal;
    # the remaining formally closed positive odd carry is not a word.
    p5=phases+(3,)
    al=[F(1750,12507),F(1750,10347),F(8022577,86273286),F(1267015,43136643),F(49053679,86273286)]
    B=12;u=tuple(map(int,'11221113'));C1=10073;C2=103079;y=611;z=991
    M5=matrix(w,cut,p5);b=[1,2**B,C1,2**B*C2]
    need(min(al)>0 and all(sum(t*c for t,c in zip(al,row))==v for row,v in zip(M5,b)),'all five-donor formal packet constraints')
    need(sum(t*xs[i] for i,t in zip(p5,al))==y,'integer anchor')
    need(G*y==3**9*C1+2**B*C2,'joint conductor payment')
    Q=lcm(*(t.denominator for t in al));need(gcd(Q,D)==1,'all coefficient primes paid')
    need(a.carry(u)==C1 and sum(u)==B,'first block literal')
    first=[F(y)]
    for e in u:first.append((3*first[-1]+5)/2**e)
    need(first[-1]==z and max(first)==2641<max(xs),'first block full ordinary native peak')
    need((3**9*z+5*C2)/F(2**15)==y,'formal closing endpoint')
    need(a.decode(C2,9,15) is None,'tail fails literal decoding')
    seq=[];seen={};q=y
    while q not in seen:
        seen[q]=len(seq);seq.append(q);top=3*q+5;q=top//(top&-top)
    need(seq[seen[q]:]==[23,37,29] and max(seq)==2641,'exact-clock repair loses the periodic source hull')
    return dict(reduction=r,primewise=records,smaller_native_cycles=cycles,
                formal=dict(phases=p5,alpha=al,Q=Q,first=u,anchor=y,boundary=z,C1=C1,C2=C2,first_states=first,
                            actual_path=seq,actual_cycle=seq[seen[q]:]))


def main():
    w=tuple(map(int,'1111312123'))
    result=dict(reductions=[reduction(w,4,(0,1,2,7)),reduction(w,3,(0,1,3,7))],
                planes=[plane(w,4,(0,1,2,7)),plane(w,3,(0,1,3,7))],
                primewise=search_primewise(tuple(map(int,'11111152'))),joint_failure=joint_payment_failure(),
                controls=a.native_controls())
    a.write_json("primitive", result)
    print(json.dumps(result,indent=2,default=str))


if __name__ == '__main__':
    main()
