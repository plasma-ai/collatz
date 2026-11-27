"""Logarithmic-window source periods: finite first tests of the dichotomy.

The proof is in attack.md. No finite run establishes DIV. A cycle is a valid
alternative, and is checked by exact state repetition, not an inferred tape.
"""
from pathlib import Path
from evidence_paths import output_path
import json
import repeated_words as rs
al,ker,mb=rs.al,rs.ker,rs.mb


def scan(y,n,p=3,beta=1,cap=2000):
    # Use the coarse positive-map bound log2(z_t+1)<=H+c*t.
    H=y.bit_length();M=2**(n-1);c=1 if p==3 else 2
    qconst=3 if p==3 else 4
    K=H+c*(n-1)+qconst*M+1
    bound=(c+1)**(M+1)*K
    hist=ker.generalized_history(y,cap+n+4,p,beta,False)
    bits=[r[0]%2 for r in hist];previous={};pairs=[];columns=[];seen={};cycle=None
    for S in range(min(bound,cap)+1):
        state=hist[S][0]
        if state in seen and cycle is None:
            cycle=(seen[state],S-seen[state])
        seen.setdefault(state,S)
        word=tuple(bits[S:S+n-1])
        if word in previous:
            u=previous[word];columns.append(bits[u:u+n]);pairs.append((u,S))
            rank,piv=mb.binary_rank([[v[j] for v in columns] for j in range(n)])
            if rank==n:
                chosen=[pairs[i] for i in piv]
                al.need(S<=bound,'explicit positive-integer logarithmic bound')
                for u,v in chosen:
                    ratio=hist[v][1]//hist[u][1]
                    for j in range(n):
                        al.need(ratio*hist[u+j][1]==hist[v+j][1],'all simultaneous source rows')
                periods=[[hist[v][1]//hist[u][1]*hist[u+j][0]-2**(v-u)*hist[v+j][0]
                          for u,v in chosen] for j in range(n)]
                al.need(mb.binary_rank(periods)[0]==n,'odd full period image')
                return dict(y=y,n=n,p=p,beta=beta,H=H,bound=bound,S=S,pairs=chosen,
                            verdict='full_odd_period_image')
        previous[word]=S
        if cycle is not None and cycle[1]<=M:
            return dict(y=y,n=n,p=p,beta=beta,H=H,bound=bound,
                        cycle_start=cycle[0],cycle_period=cycle[1],verdict='exact_short_cycle')
    return dict(y=y,n=n,p=p,beta=beta,H=H,bound=bound,cap=cap,verdict='finite_cap_no_decision')


def main():
    small=[]
    for p,beta,ys in ((3,1,range(2,502)),(5,1,range(4,502,3)),(3,-1,(4,8,40))):
        for y in ys:
            for n in (1,2,3,4):
                small.append(scan(y,n,p,beta))
    shadows=[]
    for m in (2,4,8,16,32,64):
        for n in (2,3,4):
            shadows.append(scan(8**m-4,n,cap=1500))
    longC=[]
    for k in (5,11,23,47,95,191):
        y=2*(2**k+1)//3
        for n in (2,3,4):
            longC.append(scan(y,n,cap=1500))
    rows=small+shadows+longC
    al.need(all(r['verdict']!='finite_cap_no_decision' for r in rows),'all retained finite first tests resolved')
    out=dict(small=small,shadows=shadows,long_contracting_tails=longC)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2)+'\n')
    for name,rr in out.items():
        print(name,'cases',len(rr),'full',sum(r['verdict']=='full_odd_period_image' for r in rr),
              'cycles',sum(r['verdict']=='exact_short_cycle' for r in rr),flush=True)
        if name!='small':
            for r in rr:
                print(json.dumps(r),flush=True)


if __name__=='__main__':
    main()
