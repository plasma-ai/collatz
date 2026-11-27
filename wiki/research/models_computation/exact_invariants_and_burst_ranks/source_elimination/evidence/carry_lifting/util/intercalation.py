"""Complete bounded insertion-language test, with exact original pricing.

This does not enumerate all inverse words.  The prescribed return word must
remain a subsequence.  State merging is justified by equal counts/residues
and a uniform exact sign bound; no approximate dominance is used.
"""
from pathlib import Path
import json,time

f=json.loads((Path(__file__).resolve().parents[2] / 'late_boundary/assets/fixed_source.json').read_text())
D,C0=f['D'],f['C0']
W=('OOE'*10+'EOOO')[::-1]

def need(ok,label):
    if not ok:raise ValueError(label)

def decode(code):
    return ''.join('O' if c=='1' else 'E' for c in bin(code)[3:])

def replay(n_exp,w):
    p=w.count('O');e=len(w)-p
    mod=3**(p+1);h=(4*(pow(2,n_exp,mod)-1))%mod
    u,b,d=1,0,1;partial=False
    for z in w:
        if z=='O':
            need(h%3==0,'full divisor')
            h=2*h//3;mod//=3;h%=mod
            u*=2;b*=2;d*=3
        else:
            partial |= h%3==0
            h=(2*h-1)%mod
            u*=2;b=2*b+d
    L=d*2**36-4*D*u;K=d*(D-C0)+D*(4*u+b)
    need(n_exp>abs(K).bit_length()+1,'price sign')
    need(n_exp>len(w)+2*p+20,'positivity')
    need(w[-1]=='O' and h%3!=0,'canonical endpoint')
    need(L>0 or L==0 and K>0,'original payment')
    k=0
    for z in w:
        if k<len(W) and z==W[k]:k+=1
    need(k==len(W),'return word subsequence')
    return dict(word=w,O=p,E=e,L=L,K=K,partial_O=partial,
                source_clock_offset=36,donor_clock_offset=2+len(w),
                extra_O=p-W.count('O'),extra_E=e-W.count('E'))

def search(j,ao,ae,maxstates):
    start=time.monotonic();n_exp=f['N0']+f['P']*j
    cp=[0]
    for z in W:cp.append(cp[-1]+(z=='O'))
    pmax=cp[-1]+ao;ellmax=len(W)+ao+ae
    Cbound=3**pmax*abs(D-C0)+D*2**ellmax*(4+3**pmax)
    need(n_exp>Cbound.bit_length()+1,'uniform original-price sign')
    need(n_exp>ellmax+2*pmax+20,'uniform positivity')
    powers=[3**i for i in range(pmax+2)]
    h=(4*(pow(2,n_exp,powers[-1])-1))%powers[-1]
    # key: copied position, inserted O/E, full residue, last rank parity.
    states={(0,0,0,h,0):1};levels=[];created=1;merged=0;dead=0
    for ell in range(ellmax+1):
        levels.append({'length':ell,'states':len(states)})
        nxt={}
        for (i,a,b,h,last),code in states.items():
            p=cp[i]+a;e=ell-p
            if i==len(W) and last==0 and h%3:
                L=3**p*2**36-4*D*2**ell
                if L>0:
                    cert=replay(n_exp,decode(code))
                    return dict(j=str(j),added_O_cap=ao,added_E_cap=ae,hit=cert,
                       complete=False,scope='positive certificate; search stopped on first hit',
                       states_created=created,merged=merged,dead_leaves=dead,levels=levels,
                       seconds=time.monotonic()-start)
            # A rank1 mod3 has only E descendants. Every proper unconsumed
            # original suffix still contains an O, so that branch is dead.
            if h%3==1 and i<len(W):
                dead+=1;continue
            if ell==ellmax:continue
            mod=powers[pmax+1-p]
            choices=[]
            if i<len(W):choices.append((W[i],i+1,a,b))
            if a<ao:choices.append(('O',i,a+1,b))
            if b<ae:choices.append(('E',i,a,b+1))
            for z,ii,aa,bb in choices:
                if z=='O':
                    if h%3:continue
                    hn=(2*h//3)%(mod//3);parity=0
                else:hn=(2*h-1)%mod;parity=1
                key=(ii,aa,bb,hn,parity)
                if key in nxt:merged+=1
                else:
                    nxt[key]=(code<<1)|(z=='O');created+=1
        if len(nxt)>maxstates:
            return dict(j=str(j),added_O_cap=ao,added_E_cap=ae,hit=None,complete=False,
               scope='state limit reached; NO exclusion follows',states_created=created,
               merged=merged,dead_leaves=dead,levels=levels,next_states=len(nxt),
               seconds=time.monotonic()-start)
        states=nxt
        if not states:break
    return dict(j=str(j),added_O_cap=ao,added_E_cap=ae,hit=None,complete=True,
       scope='all native words containing the prescribed original return as a subsequence, within the two insertion caps',
       states_created=created,merged=merged,dead_leaves=dead,levels=levels,
       seconds=time.monotonic()-start)

def run_checks():
    paid = search(25, 4, 2, 150000)
    need(paid['hit'] is not None, 'positive intercalation calibration')
    fixed = search(f['j'], 12, 6, 150000)
    need(fixed['complete'] and fixed['hit'] is None,
         'complete small insertion-language test')
    return {'calibration': paid, 'fixed_small': fixed}
