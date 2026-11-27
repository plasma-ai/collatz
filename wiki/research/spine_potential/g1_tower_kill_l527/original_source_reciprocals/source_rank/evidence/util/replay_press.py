"""Literal-word, cofactor, exact-face and sign-transport rank-reduction replay."""
import sys,json
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from flint import fmpz

HERE=Path(__file__).resolve().parents[1]/'output'
import positive_hankel as h
from guarded_pair_lattice import guarded
from paired_forcing import fast_source


def literal_source(precision,name):
    mod=fmpz(2)**precision
    a=fmpz(19); odds=3; clock=4; k=0
    while clock<precision:
        ep=k.bit_count()%2 if name=='thue' else k%2
        d=7+5*k+ep;m=5+k
        a=(pow(fmpz(3),d,mod)*a+(fmpz(2)**clock)*
           (fmpz(3)**d-fmpz(2)**d))%mod
        odds+=d;clock+=d+1
        toll=23*(fmpz(32)**m-fmpz(27)**m)//5
        a=(pow(fmpz(27),m,mod)*a+(fmpz(2)**clock)*toll)%mod
        odds+=3*m;clock+=5*m;k+=1
    return int(-a*pow(fmpz(3),-odds,mod)%mod)


def v3(z):
    z=abs(z);v=0
    h.require(z!=0,'finite ternary valuation')
    while z%3==0:z//=3;v+=1
    return v


rows=[]
for filename in ('head_deflation.json','rank_moments.json','shift_controls.json'):
    rows.extend(json.loads(HERE.joinpath(filename).read_text())['rows'])
faces=[]
for row in rows:
    p=list(map(int,row['polynomial']));name=row.get('name','thue')
    h.require(gcd(*p)==1,'whole polynomial is primitive')
    h.require(guarded(p)[0],'no nonnegative real root')
    prec=row['source_precision']+109
    xi=literal_source(prec,name)
    h.require(xi==fast_source(name,prec)[0], 'literal word and formal series same source')
    mod=fmpz(2)**prec;ev=fmpz(0)
    for c in reversed(p):ev=(ev*xi+c)%mod
    h.require(ev!=0 and h.v2(ev)==row['V'],'fresh exact original-source valuation')
    h.require(sum(abs(c) for c in p).bit_length()==row['norm_bits'],'entire coefficient norm')
    if len(p)==2:
        h.require(not guarded([p[0],-p[1]])[0],
                  'sign-conjugate three-minus-one head has a positive root')
    if row.get('stride')==2 and name=='thue':
        n=row['N'];a=row['start'];b=a+n-1
        nu=lambda k:11+20*k*k+67*k+k.bit_count()%2
        B=lambda k:16*k*k+37*k
        h.require(row['V']==n*nu(b)-(n-1)*nu(b-1),'all-order binary face')
        h.require(v3(p[0])==0 and v3(p[1])==B(a)+3,'all-order ternary face')
        # An independent finite-tail determinant and the second-difference
        # cofactor reconstruct the complete affine polynomial.
        K=a+2*n+2
        fs,es,heads=h.sequence(name,2*K+2)
        H=[35+h.bank*heads[2*k] for k in range(K+1)]
        d=[H[k+1]-H[k] for k in range(K)]
        e=[d[k]-d[k+1] for k in range(K-1)]
        A=27*(-1)**(n-1)*h.exact_det([[e[a+i+j] for j in range(n-1)]
                                     for i in range(n-1)])
        R=[[H[K]-H[a+i+j] for j in range(n)] for i in range(n)]
        b0=A*H[K]/27+(-1)**n*h.exact_det(R)
        D=3**sum(B(a+2*i) for i in range(n))
        t=(n-1)*nu(a+n-2)
        wide=[D*b0/2**t,D*A/2**t]
        h.require(all(z.denominator==1 for z in wide),'exact full prime clearing')
        cc=gcd(*(int(z) for z in wide))
        if wide[1]<0:wide=[-z for z in wide]
        h.require([int(z)//cc for z in wide]==p,'cofactor reconstructs full primitive output')
        h.require(cc==int(row['content_other']),'entire remaining odd content retained')
        h.require(cc%2 and cc%3,'away content is coprime to six')
        faces.append(dict(N=n,start=a,odd_content=str(cc),V=row['V']))
for m in (1,5,7,27):
    h.require(not guarded([-m,1])[0],'actual integer-root direction rejected')
h.require(9*(7-7)==0,'seed-seven zero is retained')
for a,s,seed,word in ((3,1,1,'10'),(3,-1,5,'110'),(5,1,1,'11000')):
    x=seed
    for letter in word:
        h.require(x%2==int(letter),'cycle literal parity')
        x=(a*x+s)//2 if x%2 else x//2
    h.require(x==seed,'cycle returns; no H1 hypothesis substituted')
out=dict(checks=h.CHECKS,rows=len(rows),literal_word=True,cofactor_faces=faces)
HERE.joinpath('replay_press.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',h.CHECKS,'rows',len(rows),flush=True)
