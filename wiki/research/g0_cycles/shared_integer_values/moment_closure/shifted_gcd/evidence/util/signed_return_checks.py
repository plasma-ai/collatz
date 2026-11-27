"""Exact author replay of retained cyclic-return mathematics.

Uses no discovery producer. This is not independent review.
"""

from .support import require
from .return_inputs import load_asset
from collections import Counter
from fractions import Fraction as F
from math import gcd

KNOWN={tuple(r['state']) for r in load_asset('pair_level_five_subset.json')}


def val(n):
    require(n!=0,'nonzero valuation')
    return (abs(n)&-abs(n)).bit_length()-1

def strict(l,a):
    return l>=1 and 5*(8**l-1)<21*a and 14*a<5*(8**l-1)

def reduce(l,a):
    out=[(l,a)]
    while l>=2 and a%64==15:
        l,a=l-2,(a-15)//64;out.append((l,a))
    return out

def normal(l,a):
    l,a=reduce(l,a)[-1]
    return (0,-abs(a)) if l==0 else (l,a)

def terminal(l,a):
    return l>0 and (21*a==5*(8**l-1) or (a==0 and l%2==1))

def sig(P,Q):
    lo=0 if P[0]<=Q[0] else 1
    x,y=(P,Q) if lo==0 else (Q,P)
    ratio=y[0]/x[0];l=0
    while ratio>1:ratio/=8;l+=1
    require(ratio==1,'power-eight slope ratio')
    a=8**l*x[1]-y[1];require(a.denominator==1,'integral pair offset')
    a=int(a)
    if l==0 and a>0:a=-a;lo=1-lo
    return l,a,lo

def row(Z,e):
    al,be=Z
    require(e%3==1,'permitted exponent')
    return 3*al/2**e,(3*be+5*((2**(e-1)-1)//7))/2**e

def shadow_reject(l,a):
    A,C=14*8**l,-14*a-5
    while True:
        e=val(3*C+5)
        if e>=val(A):return False
        if e%3!=1:return True
        A,C=3*A//2**e,(3*C+5)//2**e

def exact_shadow(n,record):
    E=0
    for i,(x,e) in enumerate(record['path']):
        require(n==x and val(3*n+5)==e,'signed shadow physical row')
        E+=e
        require((e%3!=1)==(i==len(record['path'])-1),'first forbidden row')
        n=(3*n+5)//2**e
    require(record['status']=='reject' and E==record['exponent_sum'],'finite shadow certificate')

def prefix(l,a,b,r,path,word):
    A=14*2**b*8**(l if path else 0)
    C=14*(8**l*r-a if path else r)-5
    for e in word:
        require(val(3*C+5)==e<val(A),'whole-cylinder exact row')
        require(e%3==1,'allowed row')
        A,C=3*A//2**e,(3*C+5)//2**e
        require(C%2==1,'odd successor numerator')
    return A,C

def covering(leaves):
    trie={};mass=F(0)
    for leaf in sorted(leaves,key=lambda x:x['bits']):
        b,r=leaf['bits'],leaf['residue']
        require(0<=r<2**b,'canonical residue')
        t=trie
        for i in range(b):
            require('leaf' not in t,'disjoint dyadic cylinders')
            t=t.setdefault((r>>i)&1,{})
        require(not t,'no duplicate or overlapping leaf');t['leaf']=True
        mass+=F(1,2**b)
    require(mass==1,'complete input partition')

def cover(rec):
    l,a=rec['state'];leaves=rec['leaves'];covering(leaves)
    for z in leaves:
        b,r=z['bits'],z['residue'];kind=z['kind']
        if kind=='reject':
            A,C=prefix(l,a,b,r,z['path'],z['word'])
            e=val(3*C+5)
            require(e==z['e'] and e<val(A) and e%3!=1,'forced rejection')
            continue
        words=z['words']
        require(len(words[0])==len(words[1])==z['rows'],'equal clock')
        P,Q=[prefix(l,a,b,r,i,w) for i,w in enumerate(words)]
        P=(F(P[0],14),F(P[1]+5,14));Q=(F(Q[0],14),F(Q[1]+5,14))
        ll,aa,lo=sig(P,Q);can=normal(ll,aa)
        if 'target' in z:require(tuple(z['target'])==can,'target signature')
        if 'low_map' in z:
            al,be=(P,Q)[lo];al/=2**b;be-=al*r
            lc,ac=reduce(ll,aa)[-1]
            if lc==0 and ac>0:be-=ac
            require([al,be]==list(map(F,z['low_map'])),'transported low map')
        if kind=='known':require(any(s in KNOWN for s in reduce(ll,aa)),'retained consumer')
        elif kind=='terminal':require(any(terminal(*s) for s in reduce(ll,aa)),'terminal')
        elif kind=='bounded':require(can in {(1,-56),(2,-88)},'bounded component')
        elif kind=='new_known':require(can in {(6,92583),(6,89738)},'new complete crossing exclusions')
        elif kind=='known_cross':require(strict(*can) and can[0]<=4,'complete small-cross theorem')
        elif kind=='shadow':require(shadow_reject(*can),'high shadow guard')
        elif kind=='boundary':require(can[0]<=1,'low boundary')
        elif kind=='cross':require(strict(*can),'strict crossing')
        elif kind=='edge':pass # The exact registered target was checked above.
        elif kind=='merge':require(P==Q,'equal affine paths')
        else:require(kind=='open','declared open leaf')

def witnesses():
    source=load_asset('residual_pair_frontier.json')
    total=0
    for rec in load_asset('guarded_crossing_returns.json')['witnesses']:
        l,a=rec['root'];u=rec['input'];b,r=rec['bits'],rec['residue']
        require(u%2**b==r,'full witness congruence')
        base=next(z for z in source if z['root']==[l,a])['cylinders'][rec['entry']['cylinder']]
        require(u%2**base['bits']==base['residue'],'original residual cylinder')
        x,y=F(u),F(8**l*u-a);P,Q=(F(1),F(0)),(F(8**l),F(-a));crossings=[]
        for t,(e,f) in enumerate(zip(*rec['words']),1):
            for z,g in ((x,e),(y,f)):
                n=14*z-5
                require(z.denominator==1 and n>5 and gcd(int(n),5)==1,'positive reduced ordinary numerator')
                require(val(3*int(n)+5)==g and g%3==1,'exact actual exponent')
            x=(3*x+5*((2**(e-1)-1)//7))/2**e
            y=(3*y+5*((2**(f-1)-1)//7))/2**f
            P,Q=row(P,e),row(Q,f)
            ll,aa,_=sig(P,Q);red=reduce(ll,aa);can=normal(ll,aa)
            require(not any(s in KNOWN or terminal(*s) for s in red),'no retained absorption')
            require(can not in {(1,-56),(2,-88)},'no expanding-component absorption')
            require(not shadow_reject(*can),'no high shadow absorption')
            if strict(*can):
                require(can[0]>=5,'no small-cross absorption')
                crossings.append([t,list(can)])
        require(crossings==rec['crossings'] and len(crossings)==1,'first canonical crossing')
        require(crossings[0][0]==len(rec['words'][0]),'final row is the first crossing')
        require([str(x),str(y)]==rec['target_pair'],'exact target values')
        require(max(x,y)/max(F(z) for z in rec['source_pair'])==F(rec['max_ratio']),'recorded maximum ratio')
        # Rank decrease on every positive input in the full cylinder.
        umin=r
        while umin<1 or 8**l*umin-a<1:umin+=2**b
        for al,be in (P,Q):
            require(al<=8**l and (al-8**l)*umin+be+a<0,'maximum descent over the entire cylinder')
        total+=1
    return total

def carry_graph():
    data=load_asset('signed_shadow_graph.json.gz')
    for n,rec in data['shadows'].items():exact_shadow(int(n),rec)
    count=0
    for rec in data['nodes']:
        if 'consumer' in rec:continue
        l,a=rec['state'];C=21*a-5*(8**l-1);s=val(C);H=C//2**s
        require((C,s,H)==(rec['carry'],rec['valuation'],rec['odd_carry']),'source carry')
        pairs=[(t-l,t) for t in range(l,(s-1)//3+1)]
        if s%3==0:
            t=s//3
            for j in range(1,data['shadows'][str(-H)]['exponent_sum']//3+1):
                if t+j>=l:pairs.append((t+j-l,t))
            if t>=l:
                for j in range(1,data['shadows'][str(H)]['exponent_sum']//3+1):pairs.append((t-l,t+j))
        expected=[]
        for kp,kq in pairs:
            e,f=1+3*kp,1+3*kq
            P,Q=row((F(1),F(0)),e),row((F(8**l),F(-a)),f)
            # Read the integrality congruence from each affine U expression.
            constraints=[];compatible=True
            for al,be in (P,Q):
                d=al.denominator*be.denominator//gcd(al.denominator,be.denominator)
                A,B=int(al*d),int(be*d);g=gcd(A,d)
                if B%g:compatible=False;break
                d//=g;A//=g;B//=g
                constraints.append((d,(-B*pow(A,-1,d))%d if d>1 else 0))
            if not compatible:continue
            (m0,r0),(m1,r1)=constraints
            if (r0-r1)%min(m0,m1):continue
            modulus,residue=max(constraints);bits=modulus.bit_length()-1
            ll,aa,lo=sig(P,Q);lc,ac=reduce(ll,aa)[-1];can=normal(ll,aa)
            al,be=(P,Q)[lo]
            if lc==0 and ac>0:be-=ac
            expected.append(dict(exponents=[e,f],bits=bits,residue=residue,target=list(can),raw=[ll,aa],low_map=[str(al),str(be)]))
        require(sorted(expected,key=str)==sorted(rec['edges'],key=str),'complete shadow-bounded row list')
        require(not rec['open_shadows'],'all requested shadows resolved in this finite test')
        count+=1
    return count

def component():
    rec=load_asset('contracting_circuit.json')[0]
    comp=rec['component'];circuits=rec['circuits']
    require(len(comp['states'])==len(comp['edges'])==33 and len(circuits)==1,'single directed circuit')
    c=circuits[0];al,be=F(1),F(0)
    for i in c['edge_ids']:
        x,y=map(F,comp['edges'][i]['low_map']);al,be=x*al,x*be+y
    require(str(al)==c['slope'] and str(be)==c['intercept'],'composed circuit map')
    require(c['start']==[4,66106] and 4096*16-66106<1<=4096*17-66106,'ordinary source minimum 17')
    require(0<al<1 and be/(1-al)<17,'strict integer descent on the full recurrent circuit')

def predecessor():
    data=load_asset('predecessor_witnesses.json')
    good={0,2,3,8}
    # Derive each necessary boundary directly from both minimal predecessors.
    for a,case,target,h in [(8048,2,(1,-19489),2),(10472,2,(1,-6561),2),
                            (11176,0,(0,-2808),3),(11176,2,(0,-351),2)]:
        high_case=(8**5*case-a)%3
        ep=1 if case==0 else 4;eq=1 if high_case==0 else 4
        P=(F(2,3),F(0)) if ep==1 else (F(16,3),F(-5,3))
        aq,bq=(F(2,3),F(0)) if eq==1 else (F(16,3),F(-5,3))
        Q=(aq*8**5,bq-aq*a)
        require(row(P,ep)==(F(1),F(0)) and row(Q,eq)==(F(8**5),F(-a)),'minimal predecessor identities')
        for _ in range(h):P=(64*P[0],64*P[1]-15)
        ll,aa,_=sig(P,Q)
        require((ll,aa)==target,'necessary predecessor boundary table')
    require({z['residue'] for z in data['backward_residue_cover']}=={r for r in range(27) if r%9 in good},'all backward input classes')
    for z in data['backward_residue_cover']:
        r=z['residue'];u=r or 27;h=z['sibling'];e=z['exponent']
        al,be=(F(2,3),F(0)) if u%3==0 else (F(16,3),F(-5,3))
        for _ in range(h):al,be=64*al,64*be-15
        v=al*u+be
        require(v.denominator==1 and v>0 and int(v)%9 in good,'positive backward ordinary value')
        require((al*27).denominator==1 and int(al*27)%9==0,'entire mod-27 cylinder')
        require(row((al,be),e)==(F(1),F(0)),'exact inverse identity')
    for rec in data['witnesses']:
        same=next(z for z in load_asset('guarded_crossing_returns.json')['witnesses']
                  if z['crossings'][-1]==rec['target'])
        require(rec['words']==same['words'] and (rec['bits'],rec['residue'])==(same['bits'],same['residue']),
                'strengthened witness retains the verified unabsorbed first-return word and domain')
        l,a=rec['root'];u=rec['input'];p,q=F(u),F(8**l*u-a)
        require(u%2**rec['bits']==rec['residue'],'strengthened witness in same dyadic cylinder')
        for e,f in zip(*rec['words']):
            for x,g in ((p,e),(q,f)):
                require(x.denominator==1 and x>0 and int(x)%9 in good and gcd(int(x),5)==1,'all strengthened inputs in A')
                require(val(42*int(x)-10)==g,'strengthened exact valuation')
            p=(3*p+5*((2**(e-1)-1)//7))/2**e
            q=(3*q+5*((2**(f-1)-1)//7))/2**f
        require([str(p),str(q)]==rec['target_pair'],'strengthened final values')
        require(int(p)%9 in good and int(q)%9 in good,'final backward-extendible values')

def main():
    n=witnesses();covers=0
    for filename in ['small_boundary_graph.json','boundary_transition_graph.json.gz']:
        for rec in load_asset(filename)['states']:cover(rec);covers+=1
    for rec in load_asset('additional_crossing_covers.json'):
        if rec['state'] in ([6,92583],[6,89738]):cover(rec);covers+=1
    for rec in load_asset('predecessor_covers.json'):cover(rec);covers+=1
    for root in load_asset('crossing_funnels.json'):
        for rec in root['certificates']:cover(rec);covers+=1
    for rec in load_asset('signed_shadow_samples.json')['records']:
        for sign,s in rec['shadows'].items():exact_shadow(int(sign)*rec['odd_carry'],s)
    nodes=carry_graph();component();predecessor()
    require(n==5 and covers==275 and nodes==1059,'retained witness and transition domains')
    print('ordinary first-return witnesses:',n,'complete/explicitly-open covers replayed:',covers)
    print('shadow-bounded successor rows checked at states:',nodes,'33-state circuit contracts above 17')
