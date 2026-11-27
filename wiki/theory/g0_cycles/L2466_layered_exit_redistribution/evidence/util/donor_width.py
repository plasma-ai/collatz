"""Exact local-run selector and complete full-donor join for a retained source.

Rebuild the source from its exponent macros. No cached target or residue table
is consumed. The two halves exhaust every donor mask exactly once.
"""
from collections import defaultdict, Counter
from itertools import product
from math import gcd, comb
from donor_cycles import num, need

MACROS=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1)

def source():
    w=tuple(e for s in MACROS for e in (1,)*s+(2,2))
    cut=w.index(1)
    return w[cut:]+w[:cut]

def phase_nums(w, n=None):
    d=2**sum(w)-3**len(w)
    n=num(w) if n is None else n
    ans=[]
    for e in w:
        ans.append(n)
        need((3*n+d)%2**e == 0,'phase division')
        n=(3*n+d)//2**e
    need(n == ans[0],'phase closure')
    return ans

def local_run(w, g):
    a=0;weights=[]
    for i,e in enumerate(w):
        weights.append(3**(len(w)-1-i)*2**a)
        a+=e
    runs=[];i=0
    while i<len(w):
        if w[i] == 1:
            i+=1
            continue
        j=i
        while j+1<len(w) and w[j+1] == 2:
            j+=1
        choices=[]
        for p in range(i,j+1):
            s=sum(weights[p+1:j+1])
            need(s%2 == 0,'integral correction')
            choices.append((p,s//2))
        runs.append((i,j,choices))
        i=j+1
    total=0; admitted=[]
    for rows in product(*(r[2] for r in runs)):
        total+=1
        cost=sum(r[1] for r in rows)
        if cost%g == 0:
            chosen={r[0] for r in rows}
            marks={r[1] for r in runs}
            f=tuple(e if e==1 else 2+(i in marks)-(i in chosen) for i,e in enumerate(w))
            need(num(f) == num(w)-cost,'subset identity')
            admitted.append(dict(cost=cost, word=f, loss=sum(p!=r[1] for (p,_),r in zip(rows,runs))))
    return dict(total=total, admitted=len(admitted), run_lengths=[j-i+1 for i,j,_ in runs],
                examples=admitted[:5], min_loss=min((r['loss'] for r in admitted if r['loss']),default=None))

def half_rows(w, marks, offset, modulus):
    rows=[]
    def rec(i,n,A,dc,lo,hi,t,mask,loss):
        if i == len(w):
            rows.append((dc,n%modulus,A,lo,hi,t,mask,loss))
            return
        e=w[i];a=(offset+i in marks)
        base=(3*n+pow(2,A,modulus))%modulus
        if e == 1:
            rec(i+1,base,A+1,dc,lo,hi,t,mask,loss)
        else:
            for d in (0,1):
                nt=t+a-d
                rec(i+1,base,A+2+a-d,dc+d,min(lo,nt),max(hi,nt),nt,
                    mask|((d==1)<<i),loss+(d==1 and not a))
    rec(0,0,0,0,0,0,0,0,0)
    return rows

def target(w, marks, cut, lm, rm):
    return tuple(e if e==1 else 2+(i in marks)-
                 (((lm>>i)&1) if i<cut else ((rm>>(i-cut))&1)) for i,e in enumerate(w))

def full_join(w,g):
    twos=[i for i,e in enumerate(w) if e==2]
    marks={i for i in twos if w[(i+1)%len(w)]==1}
    cut=twos[len(twos)//2-1]+1
    left=half_rows(w[:cut],marks,0,g)
    right=half_rows(w[cut:],marks,cut,g)
    table=defaultdict(list)
    for row in right:
        table[(row[0],row[1])].append(row)
    match=[];hist=Counter();losses=Counter();pairs=0
    for l in left:
        dc,n,A,lo,hi,t,mask,loss=l
        want=(-n*pow(3,len(w)-cut,g)*pow(pow(2,A,g),-1,g))%g
        for r in table.get((len(marks)-dc,want),[]):
            f=target(w,marks,cut,mask,r[6])
            need(sum(f)==sum(w),'division total')
            need(num(f)%g==0,'full gcd admission')
            width=max(hi,t+r[4])-min(lo,t+r[3])
            h=loss+r[7]
            need(sum(e!=f_i for e,f_i in zip(w,f)) == 2*h,'changed count')
            need(sum(e>=2 for e in w)-sum(e>=2 for e in f) == h,'exit saving')
            need(t+r[5] == 0,'profile closes')
            ns=phase_nums(w);nt=phase_nums(f)
            need(all(y<=2**width*x and x<=2**width*y for x,y in zip(ns,nt)), 'width height')
            hist[width]+=1;losses[h]+=1
            match.append(dict(word=f,width=width,loss=h,minimum_numerator=min(nt),maximum_numerator=max(nt)))
    # The half count identity proves the join covered every allowed donor set.
    lc=Counter(r[0] for r in left);rc=Counter(r[0] for r in right)
    covered=sum(n*rc[len(marks)-k] for k,n in lc.items())
    need(covered == comb(len(twos),len(marks)),'all masks covered')
    need(hist[0] == 1,'unique identity')
    return dict(cut=cut,left_rows=len(left),right_rows=len(right),covered=covered,
                admitted=len(match),width_hist=dict(sorted(hist.items())),loss_hist=dict(sorted(losses.items())),
                matches=match)
