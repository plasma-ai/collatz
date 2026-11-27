"""Targeted exact comparator/defect flights on complete declared trajectories."""
from fractions import Fraction as Q
import json
from support import OUTPUT

from backward import solve
from ownership import path, step, forward, sign, diagnostic


def limit(y):
    b=0
    while 3**(5*(b+1)) <= (y+1)**12:
        b+=1
    return b


def run(sources,max_nodes,out):
    base=OUTPUT
    data=json.loads((base/'wide_window.json').read_text())
    cache={r['y']:path(r['fresh']['owner'],r['fresh']['time']) for r in data['rows']}
    persistent=base/'flight_comparators.json'
    # Cached winners alone are not optimality certificates. Every run
    # repeats the exact inverse maximization.
    extra={}  # Always regenerate every external comparator.
    cache.update({int(y):path(v['owner'],v['time']) for y,v in extra.items()})
    rows=[]
    for n in sources:
        orbit=[]
        seen=set()
        x=n
        while x not in seen:
            if not (len(orbit) < 20000 and x.bit_length() < 1024):
                raise AssertionError('len(orbit) < 20000 and x.bit_length() < 1024')
            seen.add(x)
            orbit.append(x)
            x=step(x)
        if not (x in (1, 2)):
            raise AssertionError('x in (1, 2)')
        for y in orbit:
            if y not in cache:
                z,nodes,prunes=solve(y,limit(y),max_nodes=max_nodes)
                cache[y]=z
                extra[str(y)]=diagnostic(z)
                persistent.write_text(json.dumps(extra,indent=2)+'\n')
                print(json.dumps(dict(stage='comparator',source=n,y=y,limit=limit(y),
                                      owner=diagnostic(z),nodes=nodes,prunes=prunes)),flush=True)
        ds=[]
        for t,x in enumerate(orbit):
            y=step(x)
            p,q=forward(cache[x],x),cache[y]
            if sign(p[0]*q[2]-q[0]*p[2],p[1]*q[2]-q[1]*p[2])>0:
                from packets import first_exit
                death=first_exit(cache[x][3])
                if not (death['edge'] == [x, y] and death['time'] == cache[x][4] + 1):
                    raise AssertionError("death['edge'] == [x, y] and death['time'] == cache[x][4] + 1")
                ds.append(dict(t=t,edge=[x,y],source=diagnostic(cache[x]),target=diagnostic(cache[y])))
        transfers=[]
        for i in range(len(ds)):
            t=ds[i]['t']+1
            if t>=len(orbit):
                continue
            x=orbit[t]
            start=x
            lam=Q(1)
            max_gain=Q(1)
            max_state=x
            stop=ds[i+1]['t']+1 if i+1<len(ds) else len(orbit)
            for j in range(t,stop):
                lam*=Q(3 if x&1 else 1,2)
                x=step(x)
                gain=lam**5*Q((start+1)**4,(x+1)**4)
                if gain>max_gain:
                    max_gain,max_state=gain,x
            transfers.append(dict(edge=ds[i]['edge'],start=start,end=x,steps=stop-t,
                                  coefficient=str(lam),flight_gain_fifth=str(max_gain),
                                  max_state=max_state,has_next=i+1<len(ds)))
        blocks=[]
        for width in (1,2,3,4):
            for i in range(len(ds)-width):
                t0,t1=ds[i]['t']+1,ds[i+width]['t']+1
                lam=Q(1)
                for x in orbit[t0:t1]:
                    lam*=Q(3 if x&1 else 1,2)
                y0=ds[i]['edge'][1]
                y1=ds[i+width]['edge'][1]
                gain5=lam**5*Q((y0+1)**4,(y1+1)**4)
                blocks.append(dict(width=width,first_edge=ds[i]['edge'],last_edge=ds[i+width]['edge'],
                                   start=y0,end=y1,steps=t1-t0,coefficient=str(lam),
                                   gain_fifth=str(gain5),expands=gain5>1))
        row=dict(source=n,distinct_points=len(orbit),max_state=max(orbit),defects=ds,
                 transfers=transfers,blocks=blocks)
        rows.append(row)
        out.write_text(json.dumps(rows,indent=2)+'\n')
        print(json.dumps(dict(stage='done',source=n,defects=len(ds),
                              expanding_blocks=[z for z in blocks if z['expands']])),flush=True)
