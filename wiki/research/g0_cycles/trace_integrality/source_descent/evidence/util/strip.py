"""Exact partial strip returns and the nonliteral rounded-completion control."""

from .common import need, literal


def v2(n):
    return (n & -n).bit_length()-1


def exact_path(c,z):
    xs=c['source_values']; e=c['source']; m=c['m']; b=c['b']; K=len(e)
    path=[]
    for i in range(K):
        if not xs[i]<=z<=2*xs[i] or v2(z)>1: return None
        path.append(z)
        n=m*z+b*(1<<v2(z))
        if n%(1<<e[i]): return None
        z=n>>e[i]
    if not xs[0]<=z<=2*xs[0] or v2(z)>1: return None
    return path,z


def test(c):
    x=c['source_values'][0]
    need(x<100_000,'small anchor enumeration scope')
    defined=[]; fixed=[]
    for z in range(x,2*x+1):
        p=exact_path(c,z)
        if p is None: continue
        path,end=p; defined.append((z,end))
        if end==z:
            q=[v2(t) for t in path]
            w=tuple(e+q[(i+1)%len(q)]-q[i] for i,e in enumerate(c['source']))
            ys=[t>>a for t,a in zip(path,q)]
            need(min(w)>=1 and literal(w,c['m'],c['b'])==ys,'literal strip cycle')
            fixed.append(dict(z=z,path=path,word=w,values=ys))
    need(any(z['z']==x for z in fixed) and any(z['z']==2*x for z in fixed), 'source endpoints')
    monotone=all(a[1]<b[1] for a,b in zip(defined,defined[1:]))
    if abs(c['b'])==1: need(monotone,'unit forcing strict partial order')
    out=dict(m=c['m'],b=c['b'],anchor=x,defined=len(defined),monotone=monotone,
             fixed=fixed)
    if c['b']==1:
        rounded=[]
        for start in range(x+1,2*x):
            z=start; path=[]; defects=[]
            for e in c['source']:
                path.append(z); nz=(c['m']*z+2)//(1<<e)
                defects.append((1<<e)*nz-c['m']*z)
                z=nz
            if z==start:
                literal_ok=all(v2(z)<=1 and f==(1<<v2(z)) for z,f in zip(path,defects))
                need(not literal_ok or any(t['z']==start for t in fixed),'rounded consistency')
                rounded.append(dict(start=start,path=path,effective_forcing=defects,literal=literal_ok))
        out['rounded_interior_fixed']=rounded
    print(c['m'],c['b'],'defined',len(defined),'fixed',len(fixed),
          'rounded',len(out.get('rounded_interior_fixed',[])),flush=True)
    return out
