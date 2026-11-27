"""Separate author exact replay of the finite component and template witnesses.

No discovery graph, optimizer, or cached success bit is read. Completeness of
the row lists uses L2769's proved local shadow rule, with each rejection replayed.
"""
import json
from collections import deque
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1] / "assets"

from .support import require

def valuation(n):
    require(n!=0,'nonzero valuation input')
    return (abs(n)&-abs(n)).bit_length()-1

def edge(l,a,kp,kq):
    ep,eq=1+3*kp,1+3*kq
    P=(F(3,2**ep),F(5*((8**kp-1)//7),2**ep))
    Q=(F(3*8**l,2**eq),F(-3*a+5*((8**kq-1)//7),2**eq))
    low,high=(P,Q) if P[0]<=Q[0] else (Q,P)
    ratio=high[0]/low[0];ll=0
    while ratio>1:
        ratio/=8;ll+=1
    require(ratio==1,'dyadic relative level')
    aa=8**ll*low[1]-high[1]
    if aa.denominator!=1:return None
    aa=int(aa)
    if ll==0 and aa>0:
        aa=-aa;low=high
    raw=[ll,aa]
    while ll>=2 and (aa-15)%64==0:
        ll-=2;aa=(aa-15)//64
    if ll==0 and aa>0:
        low=(low[0],low[1]-aa);aa=-aa
    beta=low[0].denominator.bit_length()-1
    require(low[0]==F(3,2**beta) and beta>=1,'positive inverse contraction')
    cc=low[1]*2**beta
    if cc.denominator!=1:return None
    r=(-int(cc)*pow(3,-1,2**beta))%2**beta
    return dict(exponents=[ep,eq],bits=beta,residue=r,target=[ll,aa],raw=raw,
                low_map=[str(z) for z in low])

def replay_components():
    data=json.loads((HERE/'component_certificate.json').read_text())
    require(data['cell'] == [3, 5], 'specified failure cell')
    require(len(data['components']) == 2 and len(data['shadows']) == 830,
            'both specified components and every shadow witness')
    caps={}
    for start,s in data['shadows'].items():
        n=int(start);E=0
        require(s['status']=='reject','every consumed shadow explicitly rejects')
        for j,(recorded,e) in enumerate(s['path']):
            require(n==recorded,'shadow shared numerator')
            ee=valuation(3*n+5)
            require(e==ee,'exact shadow exponent')
            E+=e
            require((e%3!=1)==(j==len(s['path'])-1),'first rejecting row')
            n=(3*n+5)//2**e
        require(E==s['exponent_sum'],'shadow cumulative exponent')
        caps[int(start)]=E//3
    for index, comp in enumerate(data['components']):
        rows={tuple(r['state']):r for r in comp['rows']}
        V={tuple(r[:2]):r[2] for r in comp['slope_potential']}
        B={tuple(r[:2]):r[2] for r in comp['upper_bound']}
        require(set(rows)==set(V)==set(B),'potential state coverage')
        require(len(rows) == len(comp['rows']), 'no duplicate component rows')
        require((len(rows), max(B.values())) == ((834,1065),(5,5))[index],
                'specified component sizes and maximum bounds')
        internal = sum(tuple(e['target']) in rows
                       for rec in rows.values() for e in rec['edges'])
        require(internal == (877,5)[index], 'complete internal edge count')
        if index == 0:
            require(B[(5,11176)] == 1, 'root upper bound')
            root_edges = rows[(5,11176)]['edges']
            require(len(root_edges) == 1 and
                    root_edges[0] == edge(5,11176,0,0),
                    'sole root row requires an even input')
        require(all(v>0 for v in V.values()),'positive slope potential')
        ordinary={}
        for s,rec in rows.items():
            l,a=s;C=21*a-5*(8**l-1)
            require(C!=0,'nonzero carry')
            v=valuation(C);H=C//2**v
            pairs=[(t-l,t) for t in range(l,(v-1)//3+1)]
            if v%3==0:
                t=v//3
                require(-H in caps,'negative shadow present')
                pairs += [(t+j-l,t) for j in range(1,caps[-H]+1) if t+j-l>=0]
                if t>=l:
                    require(H in caps,'positive shadow present')
                    pairs += [(t-l,t+j) for j in range(1,caps[H]+1)]
            actual=[z for kp,kq in pairs if (z:=edge(l,a,kp,kq)) is not None]
            require(actual==rec['edges'],'complete exact local row list')
            first=max(1,-((-(a+1))//8**l))
            for u in range(first,B[s]+1):ordinary[(s,u)]=[]
            for e in actual:
                t=tuple(e['target'])
                if t not in rows:continue
                lam,mu=map(F,e['low_map'])
                require(V[t]>=lam*V[s]+1,'exact strict slope potential')
                require(B[t]>=lam*B[s]+mu,'exact upper potential')
        for (s,u),ts in ordinary.items():
            for e in rows[s]['edges']:
                t=tuple(e['target'])
                if t not in rows or (u-e['residue'])%2**e['bits']:continue
                lam,mu=map(F,e['low_map']);v=lam*u+mu
                require(v.denominator==1,'ordinary successor')
                if (t,int(v)) in ordinary:ts.append((t,int(v)))
        indegree={s:0 for s in ordinary}
        for ts in ordinary.values():
            for t in ts:indegree[t]+=1
        queue=deque(s for s,d in indegree.items() if d==0);removed=0
        while queue:
            s=queue.popleft();removed+=1
            for t in ordinary[s]:
                indegree[t]-=1
                if not indegree[t]:queue.append(t)
        require(removed==len(ordinary),'ordinary finite graph is acyclic')
        require(len(ordinary) == (12320,12)[index], 'complete bounded ordinary vertex counts')
        print('component replay',len(rows),'states',len(ordinary),'ordinary inputs; no cycles')

def replay_farkas(name):
    d=json.loads((HERE/name).read_text());labels=[tuple(z) for z in d['labels']]
    offsets={};widths=d['width'];nvar=0
    for z,w in zip(labels,widths):offsets[z]=nvar;nvar+=w
    def fs(s):
        l,a=s;C=21*a-5*(8**l-1)
        tag=(min(l,2),1 if C>0 else -1)
        if d.get('parity'):tag=(*tag,a%2)
        k=offsets[tag];v=[F(0)]*nvar;r=F(a,8**l);x=F(1,8**l)
        v[k]=r;v[k+1]=1
        if l>=2:v[k+2]=x
        if d.get('hinge'):
            h=k+(3 if l>=2 else 2)
            v[h]=max(F(0),r-F(5,14)*(1-x))
            v[h+1]=max(F(0),F(5,21)*(1-x)-r)
        return v
    total=[F(0)]*nvar;rhs=F(0);mass=F(0)
    for item in d['certificate']:
        w=F(item['weight']);require(w>=0,'nonnegative Farkas weight');mass+=w
        s,e=item['row']
        require(s!='root','this witness does not need the proposed root bound')
        kp,kq=[(v-1)//3 for v in e['exponents']]
        require(edge(*s,kp,kq)==e,'Farkas row is an exact common-input edge')
        lam,mu=map(F,e['low_map'])
        for j,(x,y) in enumerate(zip(fs(s),fs(e['target']))):total[j]+=w*(lam*x-y)
        rhs-=w*mu
    require(mass==1 and all(x==0 for x in total) and rhs<0,'exact Farkas contradiction')
    print('template replay',name,len(d['certificate']),'rows; 0 <=',rhs,'is impossible')

def replay_root_loop():
    data = json.loads((HERE / 'root_loop.json').read_text())
    require(len(data) == 1, 'one retained root return')
    rec = data[0]
    root = rec['root']
    require(root == [5, 11176] and len(rec['walk']) == 118,
            'root and complete return length')
    state = root
    slope, intercept = F(1), F(0)
    residue, bits = 0, 0
    for row in rec['walk']:
        require(row['source'] == state, 'root return adjacent states')
        kp, kq = [(e - 1) // 3 for e in row['exponents']]
        expected = edge(*state, kp, kq)
        require(expected == {k: v for k, v in row.items() if k != 'source'},
                'root return exact local row')
        beta = row['bits']
        # The current map has odd numerator slope over 2^bits. Lift its
        # least input cylinder to the full domain of the next map.
        y = slope * residue + intercept
        require(y.denominator == 1, 'integral prefix at cylinder representative')
        odd = slope * 2**bits
        require(odd.denominator == 1 and odd.numerator % 2,
                'odd full-prefix numerator slope')
        digit = ((row['residue'] - int(y)) *
                 pow(int(odd), -1, 2**beta)) % 2**beta
        residue += 2**bits * digit
        bits += beta
        lam, mu = map(F, row['low_map'])
        slope, intercept = lam*slope, lam*intercept+mu
        state = row['target']
    require(state == root and bits == 280 and slope == F(3**118, 2**280),
            'root return closes with exact total slope')
    require(str(slope) == rec['slope'] and str(intercept) == rec['intercept']
            and (residue, bits) == (rec['residue'], rec['bits']),
            'root full affine map and complete input cylinder')
    fixed = intercept / (1-slope)
    require(0 < fixed < 1 and str(fixed) == rec['fixed_point'],
            'root rational fixed coordinate below ordinary floor')
    print('root return: 118 rows, full 280-bit cylinder, fixed coordinate below one')


def run():
    replay_components()
    replay_root_loop()
    replay_farkas('template_bound.json')
    replay_farkas('template_parity_hinge.json')
