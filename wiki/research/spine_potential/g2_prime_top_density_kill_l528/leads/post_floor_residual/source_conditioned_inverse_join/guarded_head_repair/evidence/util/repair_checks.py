"""Exact scope counterexamples and denominator-clearing head repair.
Author checks only; no all-source or all-horizon coverage claim.
"""
from fractions import Fraction as F

W = 'OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE'.translate(str.maketrans('OE', '10'))


def need(test, message):
    if not test:
        raise RuntimeError(message)

def coeff(w, a=3, c=1):
    p=C=0
    for t, b in enumerate(w):
        if b=='1': p+=1; C=a*C+c*2**t
    return len(w),p,C

def orbit(n, length, a=3, c=1):
    states=[F(n)]; counts=[0]; word=''
    for t in range(length):
        x=states[-1]
        need(x.denominator % 2 == 1, 'rational is 2-adically integral')
        b=x.numerator % 2
        word+=str(b)
        states.append((a*x+c)/2 if b else x/2)
        counts.append(counts[-1]+b)
    return states,counts,word

def head_cuts(n, original, v):
    T,O,Cw=coeff(original)
    xs,os,w=orbit(n,T)
    need(w==original and all(z.denominator==1 for z in xs),'original word')
    x=xs[-1]
    M,P,Cv=coeff(v)
    y=(2**M*x-Cv)/3**P
    ys,ps,wv=orbit(y,M)
    need(wv==v and ys[-1]==x,'rational head full word and endpoint')
    A=F(3**O,2**T); k=F(3**P,2**M); gamma=k/A
    den=y.denominator;e=0
    while den%3==0: den//=3;e+=1
    need(den==1,'source has only a ternary denominator')
    h=next(i for i,p in enumerate(ps) if p>=e)
    need(all(z.denominator!=1 for z in ys[:h]),'clearing cannot be earlier')
    need(all(z.denominator==1 and z>0 for z in ys[h:]),'positive integer tail')
    cuts=[]
    for j in range(h,M+1):
        m,p,c=coeff(v[j:])
        need(2**m*x-c==3**p*ys[j], 'full suffix conductor')
        gain=F(3**p,2**m)/A
        need(gain==gamma/F(3**ps[j],2**j),'exact clearing clock')
        cuts.append((gain,j,ys[j]))
    best=max(cuts)
    return dict(n=n,x=str(x),q=str(y),gamma=str(gamma),deficit=e,
                first_integer_time=h, first_integer=str(ys[h]),
                best_gain=str(best[0]),best_cut=best[1],best_source=str(best[2]))

def main():
    # Missing ST case: a head can end before a side edge is taken.
    xs,_,u=orbit(3,2); ys,_,v=orbit(5,1)
    need((u,v)==('11','1') and xs[-1]==ys[-1]==8,'proper suffix witness')
    need(F(3,2)/F(9,4)==F(2,3),'proper suffix cannot gain on NC prefix')
    # A zero-carry head makes the carry subtraction non-strict.
    xs,os,_=orbit(27,59); A=F(3**os[-1],2**59)
    need(xs[-1]==23 and (1/A)*23==xs[-1]/A,'empty-head equality')
    heights=[]
    for t in (1,2,8,32,128):
        r=2**t-1
        xs,os,w=orbit(r,t)
        need(w=='1'*t and xs[-1]==3**t-1,'all-ones canonical source')
        height=xs[-1]/F(3**t,2**t)
        need(height==2**t-F(2,3)**t and height>=r,'physical height')
        heights.append([t,str(height)])
    n=27+2**58
    xs,os,w=orbit(n,59)
    w27=orbit(27,58)[2]
    need(w==w27+'1' and xs[-1]/F(3**os[-1],2**59)>2**58,
         '27 prefix plus one leaves every small height bound')
    # Explicit valid path that the inherited fixed-margin prune discards.
    K,E,margin=128,9,15
    n=2**K-1; x=F(3**K-1,2**E)
    need(x.denominator==1,'pruning witness endpoint integer')
    xs,os,w=orbit(n,K+E)
    need(w=='1'*K+'0'*E and xs[-1]==x,'pruning witness actual word')
    need(F(3**margin,2**(margin+E))<1 and F(3**K,2**(K+E))>1,
         'fixed-margin prune misses this valid gaining branch')
    W='OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE'.translate(str.maketrans('OE','10'))
    original='1101';n0=1203195;n1=n0+16*3**13
    base=head_cuts(n0,original,W)
    lifted=head_cuts(n1,original,W)
    need(base['q']=='974751' and base['deficit']==0,'original L5263 head')
    need(lifted['deficit']==20 and F(lifted['best_gain'])<1,'clearing repair failure')
    M,P,Cv=coeff(W);prefix=0
    for h,b in enumerate(W,1):
        prefix+=int(b)
        need(F(3**prefix,2**h)>=F(3,2),'every nonempty W prefix exceeds gain')
    need(F(base['gamma'])<F(3,2),'universal W trimming failure at every failed guard')
    rows=[]
    for k in (4,5,6,10,20):
        r=2**k*(1 if k%2==0 else 3)-1
        V='110'+'1'*(k-1)+'01'
        for j in range(9):
            n=r+2**(k+2)*j
            row=head_cuts(n,'1'*k+'00',V)
            need(F(row['best_gain'])>=2,'the L6020 rational-head repair recovers HG')
            row['k']=k;row['lift']=j;rows.append(row)
    # Generalized flow at exponent one, plus the known controls.
    need(F(1,2)+F(1,5)*F(5,2)==1,'5-adic exponent-one flow')
    minus=orbit(5,3,c=-1)[0]
    five=orbit(13,7,a=5)[0]
    need(minus==[5,7,10,5] and five==[13,33,83,208,104,52,26,13],'cycle controls')
    return dict(proper_suffix=dict(u='11',v='1',n=3,source=5,gain='2/3'),
                empty_head_equality=dict(n=27,t=59,endpoint=23),
                all_ones_heights=heights, prefix27_changed_residue=27+2**58,
                pruning=dict(source=2**128-1,K=128,E=9,margin=15),
                L5263_base=base,L5263_lift=lifted, clearing_positive_tests=rows,
                minus_cycle=[int(x) for x in minus],five_cycle=[int(x) for x in five])
