"""Test two specific fast-bottom repairs while preserving exact source closure."""
import json, sys, math
from pathlib import Path
from itertools import combinations
import gmpy2 as g
from gmpy2 import mpz,mpq
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file() and (p/'wiki').is_dir())
BASE=ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence'
sys.path.insert(0,str(BASE/'util'))
from checks import load_word
from forms import canonical,strip,val
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
K,E,seed=15601,24727,1
w0=load_word(K,E,seed)
def need(v,msg):
    if not v: raise ArithmeticError(msg)
def source(w,L=100):
    need(len(w)==K and sum(w)==E,'K,E unchanged');D=(mpz(1)<<E)-mpz(3)**K
    S=mpz(0);A=0
    for a in w: S=3*S+(mpz(1)<<A);A+=a
    need(D>0 and g.gcd(D,6)==1 and g.gcd(S,D)<D,'proper positive source');nums=[S]
    for a in w[:L]:
        z=3*nums[-1]+D;need(z%(1<<a)==0,'literal row');nums.append(z>>a)
    h=[]
    for n in nums:
        a=n.bit_length()-D.bit_length()
        if (n<D<<a) if a>=0 else (n<<-a<D): a-=1
        h.append(a)
    return dict(w=w,n=nums,h=h,D=D)
rows=[]
for recipe in json.loads((Path(__file__).resolve().parents[1]/'assets/one_run_modifications.json').read_text()):
    L=recipe['prefix_length'];changes=recipe['moved_to'];w=list(w0)
    debt=sum(w[:L])-L;need(debt==2*len(changes),'retained exponent redistribution')
    need(len(changes)==len(set(changes)) and all(i>=L and w[i]==1 for i in changes),'retained remote one rows')
    w[:L]=[1]*L
    for i in changes:w[i]=3
    debt=0
    need(debt==0,'restored total exponent');s=source(w,max(100,L+1));n,D=s['n'],s['D']
    zz=n[1]-n[0];row=dict(prefix_length=L,moved_to=changes,log2_x0=float(g.log2(mpq(n[0],D))),v2_x0plus1=val(n[0]+D,2),pair_norm=float(mpq(strip(zz),D)),strict_pair=bool(strip(zz)<D))
    if L:
        need((mpz(1)<<L)*(n[L]+D)==mpz(3)**L*(n[0]+D),'long one-run identity')
        need(val(n[0]+D,2)>=L+1,'one-run divisibility')
        need(strip(zz)*(mpz(1)<<(L+1))<=n[0]+D,'pair norm bound')
        row['bound']=float(mpq(n[0]+D,D*(mpz(1)<<(L+1))))
        for i in range(L-1):
            if s['h'][i]==s['h'][i+1]:
                j=next(j for j in range(L) if s['h'][j]!=s['h'][i]);c=canonical(s,[i,i+1,j]);T=sum((v*n[t] for t,v in c.items()),mpz(0))
                need(strip(T)==strip(zz),'legal canonical degeneration has same norm')
                row['canonical']={str(t):int(v) for t,v in c.items()};break
    rows.append(row)
# Faster random blocks: six permutations of 1^5,3, vs four of 1^3,3.
r=(E-3*(K-1))%10 or 10; mc=(3*(K-1)+r-E)//10;md=(K-1)//2-3*mc
need(min(mc,md)>0,'fast block counts')
w=json.loads((Path(__file__).resolve().parents[1]/'assets/fast_block_word.json').read_text())
need(all(sorted(w[6*j:6*j+6])==[1,1,1,1,1,3] for j in range(mc)),'retained fast climb blocks')
need(all(sorted(w[6*mc+2*j:6*mc+2*j+2])==[2,4] for j in range(md)),'retained fast descent blocks')
need(w[-1]==r,'retained closing exponent')
s=source(w);n,D=s['n'],s['D'];L=60;seen=set();vals=[]
for labs in combinations(range(L),3):
    c=canonical(s,labs);key=tuple(sorted((int(t),int(v)) for t,v in c.items() if v))
    if key in seen:continue
    seen.add(key);T=sum((v*n[t] for t,v in key),mpz(0))
    if T:vals.append((strip(T),key,val(T,2),val(T,3)))
vals.sort(key=lambda a:a[0]);gaps=[]
for a,b in zip(vals,vals[1:]):
    dm=b[0]-a[0]
    if 0<dm<2*D:
        labs=sorted(set(t for t,v in a[1])|set(t for t,v in b[1]))
        gaps.append(dict(first=a[1],second=b[1],branches=[[a[2],a[3]],[b[2],b[3]]],span=labs[-1]-labs[0],valuation_bits=a[2]+b[2]+(a[3]+b[3])*math.log2(3),gap=float(mpq(dm,D))))
fast=dict(mc=mc,md=md,closing=r,random_seed=128512,log2_x0=float(g.log2(mpq(n[0],D))),triangles=len(vals),strict_count=sum(a[0]<D for a in vals),gaps=gaps,min_norm=float(mpq(vals[0][0],D)))
result=dict(one_run=rows,fast_blocks=fast);(OUT/'fast_climb.json').write_text(json.dumps(result,indent=1));print(json.dumps(result,indent=1))
