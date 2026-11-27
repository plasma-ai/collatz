"""Symbolically derived merger family, offset criteria and selector countermodel."""
from fractions import Fraction as F
import json
from carry_graphs import CASES, R, prefix, reduce_scale, graph, failures as probe_failures
from math import gcd

fails=[]
def need(test,msg):
    if not test:fails.append(msg)
def T(x,a=3,b=1):return (a*x+b)//2 if x%2 else x//2
def trajectory(n,steps,a=3,b=1):
    vals=[n]
    for _ in range(steps):vals.append(T(vals[-1],a,b))
    return vals
def word(vals):return ''.join(str(x%2) for x in vals[:-1])
def affine(w,a=3,b=1):
    A=1;B=0
    for t,bit in enumerate(w):
        if bit=='1':A*=a;B=a*B+b*2**t
    return A,B,2**len(w)

u='11101';v='11111010111100'
au,bu,du=affine(u);av,bv,dv=affine(v)
need((au,bu,du)==(81,73,32),'original merge affine word')
need(F(dv*au,du*av)==F(512,729),'merger slope')
need(F(dv*bu-du*bv,du*av)==F(-441,729),'merger constant')
families=[]
for z in range(40):
    n=5971968*z+7335
    y=4194304*z+5151
    m=279936*z+343
    orig=trajectory(n,11);comp=trajectory(y,20)
    need(orig[4]==36*m+31,'same unchanged entry')
    need(word(orig)=='11101101110','original literal prefix')
    need(word(comp)=='11111010111100101110','competitor literal prefix')
    need(orig[5]==comp[14] and orig[-1]==comp[-1],'common actual future')
    need(F(3**14,2**20)/F(3**8,2**11)==F(729,512),'entire original price')
    families.append(dict(z=z,n=n,y=y,head=orig[4],common=orig[5],end=orig[-1]))

# Apply the family guard to the unchanged three complete-history head sequences.
guards=[]
for K,m in CASES:
    hits=[];classes=[];past_classes=[];run_extensions=[]
    for j in range(K+1):
        if m%279936==343:hits.append(j)
        classes.append(m%3)
        past_classes.append((128*m)%243)
        a=32*m+27;value=a+1;nu=0
        while value%3==0:value//=3;nu+=1
        run_extensions.append(nu)
        if j<K:
            e=0 if m%128==18 else 1
            need(m%128==R[e],'inherited head class')
            m=(243*m+106+e)//128
    need(all(c in (106,107) for c in past_classes[1:]),'normalized GE past')
    need(not hits,'mixed-family guard absent on retained heads')
    need((128*343)%243 not in (106,107),'new-family guard cannot recur inside GE')
    need(all(k in (0,1) for k in run_extensions[1:]),'all-one extension is only the existing final run')
    guards.append(dict(K=K,hits=hits,origin_mod3=classes[0],tail_mod3=sorted(set(classes[1:])),
                       origin_all_one_extension=run_extensions[0],tail_extensions=sorted(set(run_extensions[1:]))))

# Original signed-carry scale |s0|<=26, all odd-clock offsets and entry digits.
checks=0;exceptions=[]
for s0 in range(-26,27):
    for r in range(5):
        for e0 in (0,1):
            h=s0+prefix(e0,r)[0]
            q,a,b=reduce_scale(h,r)
            residues=[(b*R[ep]-a*R[e])%128 for e in (0,1) for ep in (0,1)]
            if len(set(residues))<4:
                exceptions.append(dict(s0=s0,r=r,e0=e0,h=h,q=q,a=a,b=b))
                need((s0,r)==(0,0),'only the identical-head exception')
            checks+=1

# First nonzero 3-adic resonant scale after block reindexing: ratio 3^32.
# At the only branching residue, two candidate next carries differ by D.
b=3**32;D=(b-1)//128
allowed={(b*R[ep]-R[e])%128 for e in (0,1) for ep in (0,1)}
diffs={(x-y)%128 for x in allowed for y in allowed}
need(D%128==125 and D%128 not in diffs,'first resonance has no two viable successors')
rational=[];rational_count=0
for a in range(2,41):
    for b in range(1,a):
        if gcd(a,b)!=1:continue
        g=graph(a,b);rational_count+=1
        need(g['branching']==0 and g['core']==g['fixed'],'small rational cores are fixed')
        if g['core']:rational.append(g)

# Nested positive-rational countermodel to the general converse of Proposition F.
# c_L=1/3 mod 2^L is unbounded, but same-sign surplus is <=log2(3).
sel=[]
for L in range(2,20):
    modulus=2**L;c=pow(3,-1,modulus)
    # The positive form A*x+B is divisible on this cylinder iff A*c+B=0 mod 2^L.
    # 3c=1 mod 2^L then makes A+3B a positive multiple of 2^L.
    best=None
    for A in range(modulus//3+2):
        B=(-A*c)%modulus
        if A+B==0:B=modulus
        if best is None or A+B<best[0]:best=(A+B,A,B)
    H,A,B=best
    need(3*H>=modulus,'same-sign height >=2^L/3')
    need((A+3*B)%modulus==0 and A+3*B>0,'positive rational evaluation')
    sel.append(dict(L=L,c=c,H=H,A=A,B=B))

# Native controls for the new word rewrite: never reuse ternary prices for five.
controls={}
for a,b in ((3,-1),(5,1)):
    Au,Bu,Du=affine(u,a,b);Av,Bv,Dv=affine(v,a,b)
    controls[f'{a},{b}']=dict(slope=str(F(Dv*Au,Du*Av)),
                            constant=str(F(Dv*Bu-Du*Bv,Du*Av)),
                            price_ratio=str(F(Av, Dv)/F(Au,Du)))
need(controls['3,-1']['price_ratio']=='729/512','signed native ratio')
need(controls['3,-1']['constant']=='49/81','sign changes affine guard')
need(controls['5,1']['price_ratio']=='15625/512','quinary native ratio')
extra={}
for w in ('110','101','11110111000','11110110100'):
    A,B,M=affine(w);c=(-B*pow(A,-1,M))%M
    for j in range(8):
        n=c+j*M
        if n>0:
            vals=trajectory(n,len(w))
            need(word(vals)==w and M*vals[-1]==A*n+B,'extra-target literal map')
    A5,B5,M5=affine(w,5,1)
    extra[w]=dict(A=A,B=B,M=M,residue=c,A5=A5,B5=B5)
for n,w in ((5,'110'),(17,'11110111000')):
    vals=trajectory(n,len(w),3,-1)
    need(vals[-1]==n and word(vals)==w,'positive signed-cycle control')

fails.extend('imported carry graph: '+msg for msg in probe_failures)
print(json.dumps(dict(merge_affine=dict(original=[au,bu,du],competitor=[av,bv,dv]),
                     family_examples=families,family_guard_on_retained=guards,
                     offset_checks=checks,offset_exceptions=exceptions,
                     first_resonance=dict(Dmod128=D%128,allowed=sorted(allowed),differences=sorted(diffs)),
                     rational_graph_count=rational_count,rational_nonempty=rational,
                     selector_countermodel=sel,controls=controls,extra_targets=extra,failures=fails),indent=2))
raise SystemExit(bool(fails))
