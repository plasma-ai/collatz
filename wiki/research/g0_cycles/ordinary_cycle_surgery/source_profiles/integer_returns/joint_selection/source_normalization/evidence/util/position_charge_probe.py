"""Exact cyclic position charges and the gap between affine span and choice."""
from quotient_graph_probe import *
from itertools import product


def groups(w,root):
    c,xs,D=source(w);cuts,ts,us=normalized(w,c,xs)
    blocks=[(ts[j-1]+1,2*ts[j]+1,1) for j in range(len(ts))]
    blocks=blocks[root:]+blocks[:root]
    result=[]; R=A=chi=0
    for r,a,h in blocks:
        chi=3**r*chi+(1<<A)*h;R+=r;A+=a
        if A>=R:
            result.append((R,A,chi));R=A=chi=0
    if R:
        while A<R:
            r,a,h=result.pop()
            chi=3**R*h+(1<<a)*chi;R+=r;A+=a
        result.append((R,A,chi))
    require(sum(r for r,a,h in result)==len(w),'preserved K')
    require(sum(a for r,a,h in result)==sum(w),'preserved A')
    return result

def target(gs,ps):
    w=[]
    for (r,a,_),p in zip(gs,ps):
        v=[1]*r;v[p]=a-r+1;w+=v
    return w

def charge(gs,ps):
    K=sum(r for r,a,h in gs);A=sum(a for r,a,h in gs)
    bef=0;tail=K;Q=0
    for (r,a,h),p in zip(gs,ps):
        tail-=r;E=a-r
        Q+=(1<<(bef+p+1))*3**(tail+r-p-1)*((1<<E)-1)
        bef+=a
    return Q-((1<<A)-3**K)

def check(w,enumerate_positions):
    c,xs,D=source(w);G=D//c;cuts,_,_=normalized(w,c,xs)
    rows=[]
    for root in range(len(cuts)):
        gs=groups(w,root)
        ps=[0]*len(gs);base=rho(target(gs,ps))
        require(base==charge(gs,ps),'telescoping charge identity')
        h=G
        for r,a,_ in gs:
            if r>=2:h=math.gcd(h,(1<<(a-r))-1)
        count=math.prod(r if a>r else 1 for r,a,_ in gs)
        actual=set()
        if enumerate_positions:
            for ps in product(*[range(r) if a>r else [0] for r,a,_ in gs]):
                v=target(gs,ps);n=rho(v)
                require(n==charge(gs,ps),'all-position identity')
                actual.add(n%G)
            require(len(actual)<=count,'set count')
        rows.append(dict(root=root,groups=gs,position_count=count,affine_span_step=h,
                         affine_span_coset=base%h,native_modulus=G,
                         reachable_residues=sorted(actual) if enumerate_positions else None,
                         zero_reachable=(0 in actual) if enumerate_positions else None))
    return rows

def main():
    guards=json.loads(GUARDS.read_text())
    out={}
    for name in ('pole17','failed_diagonal'):
        rows=check(guards[name]['word'],True);out[name]=rows
        print(name,'G',rows[0]['native_modulus'],
              'position counts',[r['position_count'] for r in rows],
              'span steps',[r['affine_span_step'] for r in rows],
              'zero counts',sum(r['zero_reachable'] for r in rows),flush=True)
    failure=json.loads((HERE/'quotient_graph_witness.json').read_text())['word']
    rows=check(failure,False);out['graph_failure']=rows
    print('graph_failure','group counts',sorted(set(len(r['groups']) for r in rows)),
          'span steps',sorted(set(r['affine_span_step'] for r in rows)),flush=True)
    (OUTPUT / "position_charge_results.json").write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
