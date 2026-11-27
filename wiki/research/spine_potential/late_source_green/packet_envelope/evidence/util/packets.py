"""Exact first-exit source accounting and the finite all-path defect envelope.

F is the independently certified backward comparator on 1 <= y < 8192.
Only paths staying in that endpoint window enter the envelope computation.
All arithmetic determining inequalities and extrema is in Q(sqrt(6)).
"""
from collections import deque
from fractions import Fraction as Q
import json
import math
from support import OUTPUT

from ownership import path, source, step, sign


ZERO = (Q(0), Q(0))


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def scale(a, c):
    return a[0]*c, a[1]*c


def mul(a, b):
    return a[0]*b[0]+6*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def power(a, n):
    ans = (Q(1),Q(0))
    while n:
        if n&1:
            ans = mul(ans,a)
        a = mul(a,a)
        n //= 2
    return ans


def sgn(a):
    d = math.lcm(a[0].denominator,a[1].denominator)
    return sign(int(a[0]*d),int(a[1]*d))


def score(n,t):
    z = path(n,t)
    return Q(z[0],z[2]), Q(z[1],z[2])


def factor(x):
    return Q(3 if x&1 else 1,2)


def display(a):
    return [str(a[0]),str(a[1])]


def numeric(a):
    return float(a[0])+math.sqrt(6)*float(a[1])


def first_exit(n):
    x,t,o,lam = n,0,0,Q(1)
    while 3**(5*o) <= (x+1)**12:
        if not (t <= 15 * (n + 1).bit_length() + 1):
            raise AssertionError('t <= 15 * (n + 1).bit_length() + 1')
        oldx,oldo = x,o
        o += x&1
        lam *= factor(x)
        x = step(x)
        t += 1
        # R_t = 3^(5o)/(x+1)^12 strictly increases by at least rho.
        if not (3 ** (5 * (o - oldo)) * (oldx + 1) ** 12 * 3 ** 7 >= 2 ** 12 * (x + 1) ** 12):
            raise AssertionError('3 ** (5 * (o - oldo)) * (oldx + 1) ** 12 * 3 ** 7 >= 2 ** 12 * (x + 1) ** 12')
    if not (3 ** (5 * (o - (oldx & 1))) <= (oldx + 1) ** 12):
        raise AssertionError('3 ** (5 * (o - (oldx & 1))) <= (oldx + 1) ** 12')
    # t <= 15 log_2(n+1)+1 and x+1 <= (3/2)(n+1)^10.
    if not (2 ** (t - 1) <= (n + 1) ** 15):
        raise AssertionError('2 ** (t - 1) <= (n + 1) ** 15')
    if not (2 * (x + 1) <= 3 * (n + 1) ** 10):
        raise AssertionError('2 * (x + 1) <= 3 * (n + 1) ** 10')
    return dict(source=n,time=t,odd=o,edge=[oldx,x],coefficient=str(lam))


def run():
    base = OUTPUT
    data = json.loads((base/'wide_window.json').read_text())
    Y = data['Y']
    f = {}
    owners = {}
    for row in data['rows']:
        v=row['fresh']
        f[row['y']] = score(v['owner'],v['time'])
        owners[row['y']] = v
    edges = {x:step(x) for x in range(1,Y) if step(x)<Y}
    ds = {x:sub(scale(f[x],factor(x)),f[y]) for x,y in edges.items()}
    es = {x:d if sgn(d)>0 else ZERO for x,d in ds.items()}
    defects = {x for x,e in es.items() if sgn(e)>0}
    if not (len(defects) == 11):
        raise AssertionError('len(defects) == 11')
    chosen = set()
    exits=[]
    for x in sorted(defects):
        v=owners[x]
        death=first_exit(v['owner'])
        if not (death['edge'] == [x, step(x)] and death['time'] == v['time'] + 1):
            raise AssertionError("death['edge'] == [x, step(x)] and death['time'] == v['time'] + 1")
        if not (v['owner'] not in chosen):
            raise AssertionError("v['owner'] not in chosen")
        chosen.add(v['owner'])
        if not (sgn(sub(score(v['owner'], death['time']), es[x])) > 0):
            raise AssertionError("sgn(sub(score(v['owner'], death['time']), es[x])) > 0")
        exits.append(dict(**death,defect=display(es[x]),next_owner=owners[step(x)]['owner']))
    # All-path positive and reflected signed corrections inside the window.
    indeg=dict.fromkeys(range(1,Y),0)
    for y in edges.values():
        indeg[y]+=1
    b=dict.fromkeys(range(1,Y),ZERO)
    d=dict.fromkeys(range(1,Y),ZERO)
    packets=dict.fromkeys(range(1,Y),ZERO)
    for x in defects:
        y=edges[x]
        born=scale(f[x],factor(x))
        if sgn(sub(born,packets[y]))>0:
            packets[y]=born
    start={x:x for x in range(1,Y)}
    queue=deque(x for x in range(1,Y) if indeg[x]==0)
    while queue:
        x=queue.popleft()
        if x not in edges:
            continue
        y=edges[x]
        cand=add(scale(b[x],factor(x)),es[x])
        if sgn(sub(cand,b[y]))>0:
            b[y],start[y]=cand,start[x]
        cand=add(scale(d[x],factor(x)),ds[x])
        if sgn(sub(cand,d[y]))>0:
            d[y]=cand
        cand=scale(packets[x],factor(x))
        if sgn(sub(cand,packets[y]))>0:
            packets[y]=cand
        indeg[y]-=1
        if indeg[y]==0:
            queue.append(y)
    cyc=[x for x in range(1,Y) if indeg[x]>0]
    if not (cyc == [1, 2]):
        raise AssertionError('cyc == [1, 2]')
    if not (es[1] == ZERO and es[2] == ZERO):
        raise AssertionError('es[1] == ZERO and es[2] == ZERO')
    for vals in (b,d,packets):
        # Original cycle incoming values; a full cycle contracts by 3/4.
        incoming={x:vals[x] for x in cyc}
        for x in cyc:
            cand=scale(incoming[x],factor(x))
            if vals is d:
                cand=add(cand,ds[x])
            y=edges[x]
            if sgn(sub(cand,vals[y]))>0:
                vals[y]=cand
                if vals is b:
                    start[y]=start[x]
    for x,y in edges.items():
        if not (sgn(sub(b[y], add(scale(b[x], factor(x)), es[x]))) >= 0):
            raise AssertionError('sgn(sub(b[y], add(scale(b[x], factor(x)), es[x]))) >= 0')
        if not (sgn(sub(d[y], add(scale(d[x], factor(x)), ds[x]))) >= 0):
            raise AssertionError('sgn(sub(d[y], add(scale(d[x], factor(x)), ds[x]))) >= 0')
        if not (sgn(sub(b[y], d[y])) >= 0):
            raise AssertionError('sgn(sub(b[y], d[y])) >= 0')
        if not (sgn(sub(packets[y], scale(packets[x], factor(x)))) >= 0):
            raise AssertionError('sgn(sub(packets[y], scale(packets[x], factor(x)))) >= 0')
    normtop=None
    overpay=[]
    for y in range(1,Y):
        total=packets[y] if sgn(sub(packets[y],f[y]))>0 else f[y]
        if not (total == add(f[y], d[y])):
            raise AssertionError(('packet identity', y))
        test=power(b[y],5)
        if not (sgn(sub(test, (Q((y + 1) ** 4), Q(0)))) <= 0):
            raise AssertionError('sgn(sub(test, (Q((y + 1) ** 4), Q(0)))) <= 0')
        if normtop is None or sgn(sub(scale(test,Q(1,(y+1)**4)),normtop[0]))>0:
            normtop=(scale(test,Q(1,(y+1)**4)),y)
        if sgn(d[y])>0 and sgn(sub(b[y],d[y]))>0:
            overpay.append(dict(y=y,ratio=numeric(b[y])/numeric(d[y])))
    # Compress to successive actual positive defects, never replacing states.
    chains=[]
    for z in sorted(defects):
        origin=edges[z]
        x=origin
        lam=Q(1)
        t=0
        seen=set()
        while x not in defects and x in edges and x not in seen:
            seen.add(x)
            lam*=factor(x)
            x=edges[x]
            t+=1
        if x in defects:
            lam*=factor(x)
            dest=edges[x]
            t+=1
            # Fifth power of the normalized homogeneous amplification, p=4/5.
            gain5=lam**5*Q((origin+1)**4,(dest+1)**4)
            chains.append(dict(edge_source=z,start=origin,next_edge_source=x,end=dest,
                               time=t,coefficient=str(lam),normalized_gain_fifth=str(gain5),
                               expands=gain5>1))
        else:
            chains.append(dict(edge_source=z,start=origin,exit=x,time=t,
                               coefficient=str(lam),boundary='cycle' if x in seen else 'window'))
    panel={1,2,3,7,13,20,27,31,433,703,2047,7527,63728127,193750432677795965819}
    for j in (3,5,9,22,55,128):
        panel|={2**j-1,(3**j-1)//2}
    panel_exits=[first_exit(n) for n in sorted(panel)]
    # Arithmetic separating native plus from the native-five analogue.
    if not (3 ** 5 < 2 ** 8 and 2 ** 60 > 3 ** 35 * 2 ** 4):
        raise AssertionError('3 ** 5 < 2 ** 8 and 2 ** 60 > 3 ** 35 * 2 ** 4')
    if not (2 ** 12 < 5 ** 7):
        raise AssertionError('2 ** 12 < 5 ** 7')
    y=normtop[1]
    result=dict(scope='all finite paths wholly inside 1<=y<8192; all cycle tails retained',
                defect_sources=exits,chains=chains,control_first_exits=panel_exits,
                maximal_normalized_positive_charge=dict(y=y,start=start[y],
                    value=numeric(b[y])/(y+1)**.8,exact_charge=display(b[y])),
                positive_overpayment_count=len(overpay),largest_overpayments=sorted(overpay,key=lambda z:z['ratio'],reverse=True)[:8])
    result['first_defect_packet_identity']='exact on every endpoint of the finite graph, including cycles'
    (base/'packets.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
