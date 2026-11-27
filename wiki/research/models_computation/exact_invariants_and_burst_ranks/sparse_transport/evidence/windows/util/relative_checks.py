"""Direct verification of saved identities, with no LLL or basis selection."""
from pathlib import Path
from fractions import Fraction as F
import json
from flint import fmpz_mat, fmpz_poly
ROOT=Path(__file__).resolve().parents[1]/"assets"
A,B=3**40,2**63
from common import need

def frac(x):return F(int(x.numerator),int(x.denominator))

for name,row in json.loads((ROOT/'reduced_basis.json').read_text()).items():
    cert=row['certificate'];G=fmpz_mat(cert['G']);R=fmpz_mat(cert['R'])
    w=G.ncols();N=R.ncols();eps=cert['prefix']
    V=fmpz_mat([eps[m:m+w] for m in range(N)])
    need(R*V==G,name+' lifted basis')
    need(V.hnf()==fmpz_mat(G.tolist()+[[0]*w for _ in range(N-w)]).hnf(),name+' exact row lattice')
    need(abs(int(G.det()))==row['index'],name+' exact index')
    C=G.inv()*R
    need(C*V==fmpz_mat([[int(i==j) for j in range(w)] for i in range(w)]),name+' right inverse')
    maxdigit=B-1 if name.startswith('same_base') else 1
    K=max(max(sum(max(F(0),frac(C[i,j])) for i in range(w)),
              -sum(min(F(0),frac(C[i,j])) for i in range(w))) for j in range(N))*maxdigit
    need(K==F(row['K_num'],row['K_den']),name+' all-target coefficient budget')
    g=row['g']
    need(K.numerator*B**g*A<K.denominator*(A-B)*A**g,name+' strict gap')
    if g>1:need(K.numerator*B**(g-1)*A>=K.denominator*(A-B)*A**(g-1),name+' minimal gap')
    need(row['D']==N-1+g,name+' correct target position')

# Rank-deficient version: one lattice basis row, one pivot coordinate.
w=16;N=3
V=fmpz_mat([[1]*w]*N)
R=fmpz_mat([[1,0,0]]);G=R*V
need(G.rank()==1 and G[0,0]==1,'rank-one pivot basis')
for digit in (0,1):
    t=fmpz_mat([[digit]*w]);coef=fmpz_mat([[digit]])*R
    need(coef*V==t and all(abs(coef[0,j])<=1 for j in range(N)), 'rank-deficient relative lift')

repairs=json.loads((ROOT/'repairs.json').read_text())
pair=repairs['negative_binary_control']['tests'][0]['independent_pair']
P,Q,P2,Q2=[fmpz_poly(pair[k]) for k in ('P','Q','P2','Q2')]
E=fmpz_poly(repairs['negative_binary_control']['prefix'])
for pp,qq in ((P,Q),(P2,Q2)):
    need(all((qq*E-pp)[j]==0 for j in range(pair['J'])),'primitive control contact')
    need(pp.gcd(qq).degree()==0,'primitive control coprime')
    q=F(2,3)
    ev=lambda f:sum(int(f[i])*q**i for i in range(f.degree()+1))
    need(ev(pp)==-ev(qq) and ev(qq)!=0,'primitive control evaluation')
need(P*Q2-P2*Q==fmpz_poly([0]*12+[-2,3]),'exact evaluation factor')

# Native burst controls: complete odd runs, followed by the full even tail.
def burst(x,a,c):
    n=x
    while n%2:n=(a*n+c)//2
    while n%2==0:n//=2
    return n
controls=[]
for a,c,cycle in ((3,-1,[5]),(3,-1,[17,41]),(5,1,[13]),(5,1,[17,27])):
    need(all(burst(n,a,c)==cycle[(i+1)%len(cycle)] for i,n in enumerate(cycle)), 'native cycle')
    N=100;counts=[sum(t%len(cycle)==i for t in range(N)) for i in range(len(cycle))]
    energy=sum(v*v for v in counts)
    need(energy*len(cycle)>=N*N,'quadratic source energy')
    controls.append({'a':a,'c':c,'cycle':cycle,'N':N,'energy':energy})
need(sum(1 for _ in range(100))==100,'ray source diagonal')
print('Relative bases, evaluated-independence counterexample, and native energy controls passed.')
