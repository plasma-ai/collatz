"""Independent reconstruction of retained certificates, without graph search."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"



def need(p,msg):
    if not p:raise ValueError(msg)


def numerator(w,a=3):
    s=0; n=0
    for i,e in enumerate(w):
        n+=a**(len(w)-i-1)*2**s
        s+=e
    return n


def row(z,c=1,a=3):
    y=a*z+c;e=0
    need(y!=0,'nonzero row')
    while y%2==0:y//=2;e+=1
    return y,e


def phases(w,c,a=3):
    d=2**sum(w)-a**len(w)
    v=Fraction(c*numerator(w,a),d)
    need(v.denominator==1,'whole admission')
    x=int(v);ans=[]
    for e in w:
        need(x%2==1,'odd phase')
        ans.append(x);x,f=row(x,c,a)
        need(f==e,'literal source word')
    need(x==ans[0],'whole source return')
    return ans


def colored_checks():
    count=0
    for filename in ('colored_retained_divided.json','colored_stress_divided.json'):
        for r in json.loads((HERE/"assets"/filename).read_text()):
            w,c=r['word'],r['c'];xs=phases(w,c)
            i,j,k=r['indices'];h=r['height'];delta=2*xs[i]-xs[j]-c
            need(delta%2**(h+1)==0,'paid dyadic denominator and odd output')
            z=c+delta//2**h;diff=z-xs[k]
            need(z>c and 2*z>=min(xs),'source-relative height')
            need(z==r['seed'] and xs[k]==r['phase'] and diff==r['error'],'recorded certificate')
            _,e=row(z,c)
            need((e==1)!=(w[k]==1) and diff%4==2,'nonzero opposite parity colors')
            need(abs(diff)<2*c,'strict native scaled bound')
            count+=1
    return count


def graph_checks():
    path=ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json'
    sw=list(map(int,json.loads(path.read_text())['word']))
    out=[]
    for filename in ('graph_long_rank.json','graph_long_dyadic_rank.json'):
        r=json.loads((HERE/"assets"/filename).read_text());h=r['hit'];c=r['c'];xs=phases(sw,c)
        zs=[]
        for chart in h['charts']:
            delta=sum(xs[i]-c for i in chart['plus'])-sum(xs[i]-c for i in chart['minus'])
            height=chart['height']
            need(delta%2**(height+1)==0,'paid odd graph seed')
            z=c+delta//2**height
            need(z>c and 2*z>=min(xs),'graph source-relative floor')
            zs.append(z)
        need(zs==h['states'],'all chart states')
        errors=[];tw=[]
        for z,nextz in zip(zs,zs[1:]+zs[:1]):
            y,e=row(z,c)
            need(y>c and 2*y>=min(xs),'actual image floor')
            errors.append(y-nextz);tw.append(e)
        need(tw==h['word'] and errors==h['errors'],'actual graph edges')
        need(all(e%2==0 and abs(e)<2*c for e in errors),'even strict errors')
        k,a=len(tw),sum(tw);d=2**a-3**k;n=numerator(tw)
        transport=c*n-d*zs[0]
        need(transport==h['transport'],'complete closure transport')
        # Independently compose the inhomogeneous rows.
        ncheck=0;s=0
        for e,err in zip(tw,errors):
            ncheck=3*ncheck+2**s*(c-2**e*err)
            s+=e
        need(ncheck==d*zs[0],'all intermediate errors reach the seam')
        target_rank=(a-k,sum(e>1 for e in tw))
        source_rank=(sum(sw)-len(sw),sum(e>1 for e in sw))
        need(target_rank<source_rank,'strict original rank charges')
        target_g=gcd(n,d)
        at_original_forcing=(c*n)%d==0
        true_min=None
        if at_original_forcing:
            true_min=min(phases(tw,c))
        out.append(dict(file=filename,k=k,a=a,target_rank=target_rank,
                        nonzero_edges=sum(e!=0 for e in errors),
                        target_gcd=target_g,word_admitted_at_original_c=at_original_forcing,
                        actual_target_minimum_over_c=None if true_min is None else str(Fraction(true_min,c)),
                        graph_seed_is_actual_fixed_point=transport==0))
    return out


def quotient_checks():
    count=0
    for filename in ('quotient_retained.json','quotient_stress.json'):
        for r in json.loads((HERE/"assets"/filename).read_text()):
            w,c=r['word'],r['c'];xs=phases(w,c)
            cuts=r['cuts'];ts=r['t'];us=r['u']
            for j,i in enumerate(cuts):
                need(w[i]==1 and xs[i]-c==2*3**ts[j-1]*us[j],'literal paid quotient')
                need(us[j]>0 and us[j]%2==1 and (us[j]+c)%3==0,'unit-three residue')
                need(2**(2*ts[j]+1)*us[(j+1)%len(us)]==3**(ts[j-1]+1)*us[j]+c,'whole quotient seam')
            if r['near']:
                h=r['near']['hit'];j=cuts.index(r['near']['cut']);x=us[j];states=[x];ww=[]
                for _ in h['word']:
                    x,e=row(x,c);states.append(x);ww.append(e)
                need(ww==h['word'] and states==h['states'],'actual quotient seed prefix')
                need(0<sum(ww)-len(ww)<sum(w)-len(w),'original excess')
                need(min(states)>c and abs(states[-1]-states[0])<2*c,'near return')
            count+=1
    return count


def controls():
    fixtures=[(3,-1,[1,2]),(3,-1,[1,1,1,2,1,1,4]),
              (3,1,[1,2]),(3,1,[1,1,1,2,1,1,4]),(3,1,[1]),
              (5,1,[1,1,5]),(5,1,[1,3,3]),(3,1,[2]),(3,1,[2,2])]
    for a,c,w in fixtures:
        xs=phases(w,c,a)
        for u in xs:
            for v in xs:
                delta=2*u-v-c
                if not delta:continue
                power=1
                while delta%(2*power)==0:
                    z=c+delta//power
                    if a*z+c:
                        _,ez=row(z,c,a)
                        for x,e in zip(xs,w):
                            if (ez==1)!=(e==1):
                                need(abs(z-x)>=2,'controls retain integer spacing')
                    power*=2
    # The c=-1 cycle through five has quotient u=1, not the c=1 lower bound five.
    xs=phases([1,2],-1)
    need((xs[0]+1)//6==1,'signed control escapes positive-unit quotient floor')
    return len(fixtures)
