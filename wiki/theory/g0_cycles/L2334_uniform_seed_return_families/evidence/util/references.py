"""Exact base cases for the positive 3x-1 reference-prefix SD lemma.

Long prefixes are covered by the proved inequality at m>=15, H>=8.
Short prefixes have the all-height finite SD-failure bound derived from
B*K=N*v+R. This does not assert coverage of arbitrary prefixes.
"""
from pathlib import Path
import json

def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def val(x):
    require(x!=0,'nonzero valuation argument')
    return (abs(x)&-abs(x)).bit_length()-1

cycles=[]
for root in [1,5,17]:
    x=root;xs=[];es=[]
    while x not in xs:
        xs.append(x);z=3*x-1;a=val(z);es.append(a);x=z>>a
    require(x==root,'reference starts on its cycle')
    cycles.append({'root':root,'values':xs,'alpha':es})
require(max(x for c in cycles for x in c['values'])==91,'reference size')
require(max(a for c in cycles for a in c['alpha'])==4,'reference next exponent')

M=15;K=91
require((1<<(2*M+2))-K*(1<<(M+1))>3*K*3**M,'uniform long-prefix base')

tests=0;high=[];fail=[];maxH=0
for cycle in cycles:
    for start in cycle['values']:
        x=start;P=0;Rpre=0;Npre=1;word=[]
        for m in range(M):
            R=3*Rpre+(1<<P);N=3*Npre
            cap=(R*((1<<(P+1))+N))>>(P+1)
            hmax=cap.bit_length();maxH=max(maxH,hmax)
            inv=pow(N,-1,1<<(P+hmax+1))
            for H in range(8,hmax+1):
                n=(1<<H)-1;mod=1<<(P+H+1)
                v=(n*R*inv)&(mod-1);tests+=1
                if not 0<3*v<n:continue
                num=n*R-N*v
                require(num>0 and num%mod==0,'high cylinder')
                A=val(num);s=num>>A;ell=A-P
                require(ell>H,'terminal high')
                row={'reference':start,'m':m,'prefix':word[:],'H':H,'v':v,'s':s,'ell':ell}
                high.append(row)
                if s>v:fail.append(row)
            a=val(3*x-1)
            # Check the exact positive reference identity before extending.
            require(Npre*start-Rpre==(1<<P)*x,'reference affine identity')
            word.append(a);x=(3*x-1)>>a
            Rpre=3*Rpre+(1<<P);P+=a;Npre*=3
require(not fail,'reference-prefix SD failure')

# Independently check all actual three-free seed unions at H=3,...,7.
small=[]
for H in range(3,8):
    n=(1<<H)-1
    while n%3==0:n//=3
    seen=set();count=0
    for v in range(1,(n-1)//3+1,2):
        z=n-3*v;y=z>>val(z)
        while y not in seen:
            seen.add(y);z=3*y+n;a=val(z);s=z>>a
            if a>H:
                require(s<=v,'small-height SD')
                count+=1
            y=s
    small.append({'H':H,'n':n,'vertices':len(seen),'high_occurrences':count})

# Direct replay of two infinite-height families' valid high members.
examples=[]
for H,v,prefix in [(11,227,[1]),(13,2123,[1,2])]:
    n=(1<<H)-1;z=v
    for a in prefix:
        q=3*z-n;require(val(q)==a,'example prefix');z=q//(1<<a)
    q=3*z-n;ell=val(q);s=-q//(1<<ell)
    require(ell>H and 0<s<=v,'example high return')
    examples.append({'H':H,'v':v,'prefix':prefix,'ell':ell,'s':s})

out={'cycles':cycles,'long_prefix_base_m':M,'short_prefix_tests':tests,
     'max_height_tested':maxH,'short_high_cases':high,'small_heights':small,
     'examples':examples,'failures':fail}

print(json.dumps(out,indent=2))

require(tests==1435 and maxH==33, 'complete reference base domain')

RESULT = out
