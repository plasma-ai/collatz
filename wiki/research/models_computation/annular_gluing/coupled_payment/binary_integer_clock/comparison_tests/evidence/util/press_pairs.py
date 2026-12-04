"""First tests of two independent polynomial comparisons and low-rank fallback."""
import json
import sys
import math
from fractions import Fraction as F
from pathlib import Path
from sympy import Matrix, eye

P,Q,R=243,128,115
HERE=Path(sys.argv[1])


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def compare(y,word):
    n=len(word); d=3*n//4; eps=list(map(int,word))
    state=y
    need(y>0 and y%R==106,'native original')
    for e in eps:
        need((state+e)%Q==0,'literal native phase')
        state=(P*state+R*e)//Q
    rows=[[eps[k-j] for j in range(d+1)] for k in range(d+1,n)]
    if rows:
        vectors=Matrix(rows).nullspace()
        base=[]
        for v in vectors:
            l=math.lcm(*(int(x.q) for x in v))
            base.append([int(l*x) for x in v])
        basis=Matrix(base).lll()
    else:
        basis=eye(d+1)
    evaluated=[]
    for row in range(basis.rows):
        b=list(map(int,basis.row(row)))
        a=[sum(b[j]*eps[k-j] for j in range(k+1)) for k in range(d+1)]
        U=sum(b[j]*Q**j*P**(d-j) for j in range(d+1))
        V=sum(a[j]*Q**j*P**(d-j) for j in range(d+1))
        D=P*y*U+R*V
        h=sum(map(abs,b))
        need(D%Q**n==0,'integer dividend')
        need(D%R==(-2*U)%R,'native dividend class without a sign assumption')
        need(abs(D)<=P**(d+1)*h*(y+1),'absolute coefficient consumer')
        evaluated.append({'b':b,'a':a,'U':U,'V':V,'H':h,'D':D})
    full_rank=0; anchor=None
    for e in evaluated:
        if not(e['U'] or e['V']):
            continue
        if anchor is None:
            anchor=e; full_rank=1
        elif anchor['U']*e['V'] != anchor['V']*e['U']:
            full_rank=2; break
    small=[e for e in evaluated if e['H']<=(n+1)**2]
    pair=None
    for i,a in enumerate(small):
        for b in small[i+1:]:
            determinant=a['U']*b['V']-b['U']*a['V']
            if determinant:
                need(a['D'] or b['D'],'distinct ratios cannot both be the source direction')
                paid=a if a['D'] else b
                need(abs(paid['D'])>=Q**n,'nonzero absolute dividend')
                pair={'first':a,'second':b,'determinant':determinant}
                break
        if pair:
            break
    coherent=next((e for e in small if e['U'] and e['U']*e['V']>=0),None)
    return {'N':n,'y':y,'word':word,'full_evaluation_rank':full_rank,
            'pair':pair,'coherent_fallback':coherent,
            'small_basis_count':len(small),'basis_count':len(evaluated)}


def bm(s):
    C=[F(1)]; B=[F(1)]; L=0; m=1; prev=F(1)
    for n in range(len(s)):
        discrepancy=sum(C[i]*s[n-i] for i in range(L+1))
        if not discrepancy:
            m+=1; continue
        old=C[:]; ratio=discrepancy/prev
        C += [F(0)]*max(0,len(B)+m-len(C))
        for j,c in enumerate(B):
            C[j+m]-=ratio*c
        if 2*L<=n:
            L=n+1-L; B=old; prev=discrepancy; m=1
        else:
            m+=1
    return C[:L+1]


def low_rank_screen(max_order=7):
    records=[]; bad=[]; passes=0
    for order in range(1,max_order+1):
        accepted=nonperiodic=guarded=0
        for bits in range(1<<(2*order)):
            s=[(bits>>i)&1 for i in range(2*order)]
            C=bm(s)
            r=len(C)-1
            if r!=order:
                continue
            while len(s)<4*order+4:
                nxt=-sum(C[i]*s[-i] for i in range(1,r+1))
                if nxt not in (0,1):
                    break
                s.append(int(nxt))
            if len(s)<4*order+4:
                continue
            accepted+=1; passes+=1
            states=[tuple(s[i:i+r]) for i in range(len(s)-r+1)]
            periodic=len(set(states))<len(states)
            nonperiodic+=not periodic
            quadratic_dimension=r*(r+3)//2
            if len(s)>=quadratic_dimension:
                guarded+=1
                extension=s[:]
                while len(extension)<quadratic_dimension+2*r+10:
                    nxt=-sum(C[i]*extension[-i] for i in range(1,r+1))
                    need(nxt in (0,1),'quadratic-order Boolean continuation')
                    extension.append(int(nxt))
            A=[sum(C[j]*s[k-j] for j in range(k+1)) for k in range(r)]
            v=sum(A[i]*F(Q,P)**i for i in range(len(A)))
            u=sum(C[i]*F(Q,P)**i for i in range(len(C)))
            if u and u*v<0:
                bad.append({'order':r,'word':''.join(map(str,s)),
                            'C':[str(c) for c in C],'A':[str(a) for a in A],
                            'value':str(v/u),'periodic_state_seen':periodic})
        records.append({'order':order,'accepted':accepted,'no_repeated_state':nonperiodic,
                        'quadratic_guard_passes':guarded})
    return {'orders':records,'negative_values':bad,'accepted_total':passes}


previous=json.loads((HERE/'pade_separation.json').read_text())
rows=[compare(r['y'],r['word']) for r in previous['minimizers']+previous['random_survivors']]
screen=low_rank_screen()
# A nonperiodic binary prefix whose full comparison space has only one ratio.
period=10
N=84
word=''.join(str(int(i%period==0)+int(i%(period+1)==1)) for i in range(N))
need(set(word)<=set('01'),'CRT union is binary before its first overlap')
modulus=Q**N
carry=sum(int(e)*Q**i*P**(N-1-i) for i,e in enumerate(word))
residue=-R*carry*pow(P,-N,modulus)%modulus
y=residue+modulus*((106-residue)*pow(modulus,-1,R)%R)
family=compare(y,word)
B=[1]*period+[0]+[-1]*period
A=[1]+[2]*period
need(len(B)-1+3*N//4<N,'cross product degree below vanishing order')
for k in range(N):
    c=sum(B[j]*int(word[k-j]) for j in range(min(k,len(B)-1)+1))
    need(c==(A[k] if k<len(A) else 0),'exact rational generator')
U=sum(F(b)*F(Q,P)**j for j,b in enumerate(B))
V=sum(F(a)*F(Q,P)**j for j,a in enumerate(A))
need(U>0 and V>0,'positive generator fallback')
need(family['full_evaluation_rank']==1 and family['pair'] is None,'pair-only proposal fails')
need(int(100%10==0)+int(100%11==1)==2,'first nonbinary term')
states=[word[i:i+20] for i in range(N-20+1)]
need(len(states)==len(set(states)),'no repeated recurrence state in the prefix')
need(N<20*(20+3)//2,'quadratic guard does not bless the late-overlap family')
family.update({'period':period,'first_nonbinary_index':100,'first_nonbinary_value':2,
               'generator_B':B,'generator_A':A,'generator_height':sum(map(abs,B)),
               'state_order':20,'quadratic_guard_threshold':230,'no_repeated_state':True})
out={'comparisons':rows,'low_rank_screen':screen,
     'positive_nonperiodic_rank1_family':family,
     'sample_count':len(rows),'pair_count':sum(r['pair'] is not None for r in rows),
     'rank1_count':sum(r['full_evaluation_rank']==1 for r in rows),
     'coherent_fallback_count':sum(r['pair'] is None and r['coherent_fallback'] is not None for r in rows)}
(HERE/'press_pairs.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('comparisons','positive_nonperiodic_rank1_family')}))
print('rank1 repair:', {k:family[k] for k in ('N','period','first_nonbinary_index','first_nonbinary_value','generator_height','no_repeated_state')})
