"""Compose every exact local carry edge in retained finite strips.

Enumerates entrance integers, not already supplied target words. The zero
stretches use their compressed arithmetic progression; the other edges use
their exact legal power, valuation and integrality tests. Reports the complete
partial return and its signed diagonal crossings, with full carry remainders.
"""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from paths import OUT, ROOT, EV, ASSETS, half_sources
sys.path.insert(0,str(EV))
from util.model import profile, rho, replay, legal_heights, numerator
from cycle_cells import need, cell


def vp(x):
    return (x & -x).bit_length()-1


def rotate(p,cut):
    w=p['w']; return profile(w[cut:]+w[:cut])


def compose(p,f):
    t=p['t']; H=p['H']; alpha=p['alpha']
    rawP=[f*(s+u)/2 for s,u in zip(p['S'],p['U'])]
    need(all(z.denominator==1 for z in rawP),'actual reference ordinary')
    P=list(map(int,rawP)); U=p['U']; S=[int(f*z) for z in p['S']]
    need(all(z.denominator==1 and z for z in U),'complete integer U')
    U=list(map(int,U))
    blocks={}
    for i in range(t):
        if H[i] or (i>0 and not H[i-1]): continue
        end=i+1
        while end<t and H[end]==0: end+=1
        r=end-i;c=sum(alpha[i:end])
        if end<t or H[t]!=0:
            need(c==vp(abs(U[i])),'maximal zero block consumes two-adic content')
        blocks[i]=(end,r,c)
    pairs=[]; fixes=[]; defects=Counter(); deaths=Counter(); compressed=0
    for start in range(1,S[0]):
        x=start;i=0;trace=[x]
        while i<t:
            if vp(x)>H[i]: deaths[(i,'height')]+=1;break
            if i in blocks:
                end,r,c=blocks[i]; k=x-P[i]
                if k%2**c: deaths[(i,'zero_lattice')]+=1;break
                z=k//2**c
                need(-(P[i]//2**c)<=z<=(S[i]-P[i])//2**c,'exact entrance interval')
                y=P[end]+3**r*z
                # Check each inverse phase on the selected entrance, not only endpoints.
                for j in range(i,end):
                    top=3*x+f
                    need(top%2**alpha[j]==0 and x%2==1,'all zero-block internal phases')
                    x=top//2**alpha[j];trace.append(x)
                need(x==y,'compressed equals literal zero block')
                eta0=k%abs(U[i]);eta1=(y-P[end])%abs(U[end])
                need(2**c*eta1==3**r*eta0,'transport all remainders')
                compressed+=1;i=end
            else:
                q=vp(x);top=3*x+f*2**q
                if top%2**alpha[i]: deaths[(i,'division')]+=1;break
                y=top//2**alpha[i]
                qp=vp(y)
                if qp>H[i+1]: deaths[(i+1,'height')]+=1;break
                need(alpha[i]+qp-q>=1,'physical exponent positive')
                # Exact single-edge residue class in entrance coordinates.
                e=alpha[i]+qp-q
                residue=((2**e-f)*pow(3,-1,2**(e+1)))%2**(e+1)
                need((x//2**q-residue)%2**(e+1)==0,'edge arithmetic progression')
                x=y;trace.append(x);i+=1
            need(0<x<S[i],'positive target and complement')
        else:
            if vp(x)>H[t]: deaths[(t,'height')]+=1;continue
            need(tuple(trace)==replay(p,start,f),'composition matches independent literal replay')
            delta=x-start; pairs.append((start,x));defects[delta]+=1
            eta0=(start-P[0])%abs(U[0]);etat=(x-P[t])%abs(U[t])
            A0=(start-P[0]-eta0)//U[0];At=(x-P[t]-etat)//U[t]
            need((At+A0+f)*U[0]==etat-eta0-delta,'full open-seam defect')
            if delta==0:
                need(etat==eta0 and At==-A0-f,'both exact carry seams')
                q=list(map(vp,trace));n=numerator(p['c'],q[:-1])
                need(p['D']*start==f*n,'entire conductor D')
                fixes.append(dict(start=start,R=trace,q=q,A0=A0,At=At,eta0=eta0))
    transitions=[]
    for left,right in zip(pairs,pairs[1:]):
        dl=left[1]-left[0];dr=right[1]-right[0]
        if dl>0 and dr<0:
            transitions.append(dict(left=left,right=right,gap=right[0]-left[0],defects=[dl,dr]))
    need(dict(pairs).get(P[0])==P[t] and dict(pairs).get(P[t])==P[0], 'both source strands survive with swap')
    return dict(t=t,a=p['a'],entrance_count=S[0]-1,return_count=len(pairs),
                fixed_count=len(fixes),fixes=fixes,zero_blocks=blocks,
                compressed_traversals=compressed,source_pair=[P[0],P[t]],
                defect_min=min(defects),defect_max=max(defects),
                downward_sign_crossings=transitions,
                deaths=[dict(phase=i,reason=reason,count=n) for (i,reason),n in sorted(deaths.items())])


def main():
    native=json.loads((EV/'assets/modular_transport.json').read_text())['sources']
    names=('forcing47','forcing2617','corridor233','projection233','closure2617')
    sources=[r for r in native if r['name'] in names]
    extra=json.loads((EV/'assets/transport_continuation.json').read_text())['empty_sources']
    sources += [dict(name='empty'+str(r['forcing']),f=r['forcing'],word=r['word'])
                for r in extra if r['forcing'] in (2483,6511)]
    sources += [dict(name='empty'+str(r['f']),f=r['f'],word=r['word'])
                for r in half_sources()]
    out={}
    for r in sources:
        p=profile(r['word']);f=r['f']
        cut=min(range(p['t']),key=lambda i:p['S'][i])
        p=rotate(p,cut)
        z=compose(p,f);z.update(f=f,cut=cut,source_word=list(p['w']))
        if r['name'] in names:
            by_words={f*numerator(p['c'],q)//p['D'] for q in legal_heights(p['alpha'],p['H'][:p['t']])
                      if f*numerator(p['c'],q)%p['D']==0}
            need(by_words=={v['start'] for v in z['fixes']},'complete independent height enumeration')
        else:
            need(z['fixed_count']==0,'empty retained strip')
        out[r['name']]=z
        print(json.dumps({k:v for k,v in z.items() if k not in ('fixes','source_word','deaths','downward_sign_crossings')}
                         | dict(name=r['name'],crossings=z['downward_sign_crossings'][:3])),flush=True)
    need(sum(out[n]['fixed_count'] for n in names)==107,'all 107 targets supplied by composed entrance search')
    (OUT/'literal_composition.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__': main()
