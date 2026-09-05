#!/usr/bin/env python3
"""Exact mini-port of Angeltveit's path-merging sieve (Lemmas 2.7--2.8)."""
import argparse,csv,hashlib,json,time
from pathlib import Path

def T(n):return n//2 if n%2==0 else (3*n+1)//2

def classify(N,deadline,use_merge):
    domain=1<<(N-2); active=bytearray(b'\1')*domain; stack=[(3,8,2,2)]
    nodes=branches=descent_prunes=merge_prunes=weighted=leaves=0;t0=time.monotonic()
    while stack:
        if nodes&65535==0 and time.monotonic()>deadline:raise TimeoutError(('classify',N,nodes))
        n0,m,k,f=stack.pop();nodes+=1
        assert n0%4==3 and n0<(1<<k) and m==iterate(n0,k)
        reason=None
        if m<n0:reason='descent'
        elif use_merge and f>0 and m%3==2 and (2*m-1)//3<n0:
            # For every lift n=n0+2^k*a in this low-bit class,
            # T^k(n)=m+3^f*a and its merging predecessor is
            # (2m-1)/3 + 2*3^(f-1)*a.  The coefficient inequality
            # below makes the classwise pruning implication explicit.
            assert 2*3**(f-1) <= 1<<k
            reason='merge'
        if reason:
            count=1<<(N-k);base=(n0-3)>>2;stride=1<<(k-2)
            active[base::stride]=b'\0'*count;weighted+=count
            if reason=='descent':descent_prunes+=1
            else:merge_prunes+=1
            continue
        if k==N:leaves+=1;continue
        p3=3**f;bit=1<<k
        if m%2==0:
            low=(n0,m//2,k+1,f);num=3*(m+p3)+1;assert num%2==0
            high=(n0+bit,num//2,k+1,f+1)
        else:
            num=3*m+1;assert num%2==0;low=(n0,num//2,k+1,f+1)
            assert (m+p3)%2==0;high=(n0+bit,(m+p3)//2,k+1,f)
        stack.extend((high,low));branches+=1
    survivors=sum(active);assert survivors==leaves and weighted+survivors==domain
    return active,dict(nodes=nodes,branches=branches,descent_prune_nodes=descent_prunes,
        pathmerge_prune_nodes=merge_prunes,weighted_pruned_inputs=weighted,
        survivors=survivors,seconds=time.monotonic()-t0)

def iterate(n,k):
    for _ in range(k):n=T(n)
    return n

def direct(N,active,deadline,use_merge):
    mis=steps=surv=desc=merge=0;first=[];t0=time.monotonic()
    for idx,got in enumerate(active):
        if idx&65535==0 and time.monotonic()>deadline:raise TimeoutError(('direct',N,idx))
        n=3+4*idx;m=n;reason=None
        for _ in range(N):
            m=T(m);steps+=1
            if m<n:reason='descent';desc+=1;break
            if use_merge and m%3==2 and (2*m-1)//3<n:reason='merge';merge+=1;break
        expect=0 if reason else 1
        if got!=expect:
            mis+=1
            if len(first)<10:first.append((n,int(got),expect,m,reason))
        surv+=expect
    return dict(direct_steps=steps,direct_survivors=surv,direct_descent_exclusions=desc,
        direct_pathmerge_exclusions=merge,mismatches=mis,first_mismatches=first,
        seconds=time.monotonic()-t0)

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--Ns',default='20,22,24');ap.add_argument('--timeout-seconds',type=int,default=300);ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();Ns=[int(x) for x in a.Ns.split(',')];assert all(8<=N<=26 for N in Ns);a.out.mkdir(parents=True,exist_ok=True)
    deadline=time.monotonic()+a.timeout_seconds;rows=[]
    for N in Ns:
        base,b=classify(N,deadline,False);merged,m=classify(N,deadline,True);v=direct(N,merged,deadline,True)
        assert v['mismatches']==0 and v['direct_survivors']==m['survivors']
        row=dict(N=N,domain=1<<(N-2),unmerged=b,merged=m,direct_merged=v,
            node_reduction=b['nodes']-m['nodes'],node_reduction_ppm=(b['nodes']-m['nodes'])*1_000_000//b['nodes'],
            merged_states_per_input_num=m['nodes'],merged_states_per_input_den=1<<(N-2),
            unmerged_to_merged_time_ratio=b['seconds']/m['seconds'] if m['seconds'] else None,
            direct_to_merged_time_ratio=v['seconds']/m['seconds'] if m['seconds'] else None)
        rows.append(row)
    result={'source':'Angeltveit, arXiv:2602.10466v1, Lemmas 2.7-2.8 and Algorithm 2',
      'merge_rule':'m=T^k(n0) == 2 mod 3 and (2m-1)/3 < n0',
      'scope':'n == 3 mod 4; first N modified-Collatz steps; exact exhaustive validation',
      'rows':rows}
    out=a.out/'result.json';out.write_text(json.dumps(result,indent=2)+'\n')
    flat=a.out/'scaling.csv'
    with flat.open('w',newline='') as f:
        fields=['N','domain','unmerged_nodes','merged_nodes','pathmerge_prune_nodes','survivors','mismatches','node_reduction_ppm','unmerged_seconds','merged_seconds','direct_seconds']
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for r in rows:w.writerow(dict(N=r['N'],domain=r['domain'],unmerged_nodes=r['unmerged']['nodes'],merged_nodes=r['merged']['nodes'],pathmerge_prune_nodes=r['merged']['pathmerge_prune_nodes'],survivors=r['merged']['survivors'],mismatches=r['direct_merged']['mismatches'],node_reduction_ppm=r['node_reduction_ppm'],unmerged_seconds=r['unmerged']['seconds'],merged_seconds=r['merged']['seconds'],direct_seconds=r['direct_merged']['seconds']))
    sums=a.out/'SHA256SUMS';sums.write_text(''.join(f'{digest(p)}  {p.name}\n' for p in (Path(__file__),out,flat)))
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
