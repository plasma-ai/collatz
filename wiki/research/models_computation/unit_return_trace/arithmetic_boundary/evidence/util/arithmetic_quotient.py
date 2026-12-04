"""Exact same-successor quotient, including literal terminal and upper exits.
It is an integer-lattice chain quotient, not an assertion of acyclicity.
"""
from checks import require
import json
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)
MAPS={'plus3':(3,1,4,1),'plus5':(5,1,16,3),'minus3':(3,-1,4,-1),'threshold10':(3,1,4,1)}
def succ(n,name):
    if name=='threshold10' and n==103:return 31
    m,s,_,_=MAPS[name];v=m*n+s
    while v%2==0:v//=2
    return v

def root(n,name):
    _,_,a,b=MAPS[name]
    while (n-b)%a==0:
        k=(n-b)//a
        if k<1 or k%2==0:break
        if name=='threshold10' and k==103:break
        require(succ(n,name)==succ(k,name), 'arithmetic_quotient.py: succ(n,name)==succ(k,name)')
        n=k
    return n

def times(V,edges):
    ans={};cycles=set()
    for n in V:
        if n in ans:continue
        path=[];loc={};q=n
        while q not in ans and q in edges and q not in loc:
            loc[q]=len(path);path.append(q);q=edges[q]
        if q in loc:
            cyc=path[loc[q]:];cycles.add(tuple(sorted(cyc)));t=None
        elif q not in edges:t=0
        else:t=ans[q]
        for p in reversed(path):
            t=None if t is None else t+1;ans[p]=t
    return ans,sorted(cycles)

rows=[]
for name in MAPS:
    for H in (19,31,255,1023,4095,16383):
        V=list(range(3,H+1,2));U={n:root(n,name) for n in V};C=sorted(set(U.values()))
        literal={n:succ(n,name) for n in V}
        edge={n:(literal[n] if 1<literal[n]<=H else ('terminal' if literal[n]==1 else 'upper',literal[n])) for n in V}
        # A class whose representative is 1 is still an internal state; literal 1 is a separate boundary.
        carrier={c:succ(c,name) for c in C}
        qe={c:(root(carrier[c],name) if 1<carrier[c]<=H else ('terminal' if carrier[c]==1 else 'upper',carrier[c])) for c in C}
        for n in V:
            require(literal[n]==carrier[U[n]], 'arithmetic_quotient.py: literal[n]==carrier[U[n]]')
            out=U[edge[n]] if isinstance(edge[n],int) else edge[n]
            require(out==qe[U[n]], 'arithmetic_quotient.py: out==qe[U[n]]')
        e,cyc=times(V,edge);qtime,qcyc=times(C,qe)
        require(all(e[n]==qtime[U[n]] for n in V), 'arithmetic_quotient.py: all(e[n]==qtime[U[n]] for n in V)')
        require(sorted(tuple(sorted(U[n] for n in c)) for c in cyc)==qcyc, 'arithmetic_quotient.py: sorted(tuple(sorted(U[n] for n in c)) for c in cyc)==qcyc')
        # Explicit inverse lift of every quotient cycle, by the previous vertex's literal carrier.
        for c in qcyc:
            lift={carrier[v] for v in c}
            require(len(lift)==len(c) and {succ(v,name) for v in lift}==lift, 'arithmetic_quotient.py: len(lift)==len(c) and {succ(v,name) for v in lift}==lift')
        hidden=[(c,carrier[c],root(carrier[c],name)) for c in C if carrier[c]>H and root(carrier[c],name)<=H]
        row=dict(name=name,H=H,vertices=len(V),quotient_vertices=len(C),internal_rep_1=(1 in C),
                 literal_cycles=cyc,quotient_cycles=qcyc,hidden_upper_exits=hidden,
                 exact_times=True,boundary_commutation=True,
                 e25=e.get(25),e19=e.get(19),quotient_e25=qtime.get(U.get(25)),quotient_e19=qtime.get(U.get(19)))
        rows.append(row)
        print(json.dumps({k:(len(v) if k=='hidden_upper_exits' else v) for k,v in row.items()}),flush=True)
(BASE/'arithmetic_quotient.json').write_text(json.dumps(rows,indent=2))
