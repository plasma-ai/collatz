#!/usr/bin/env python3
"""Exact prefix-code collision DP, validated against full-address enumeration."""
import argparse, json, math, pathlib, time

def arrays(g,E):
    lower=[0]+[(3**t).bit_length() for t in range(1,g)]+[E]
    F=[[0]*(E+1) for _ in range(g+1)]; F[0][0]=1
    for t in range(1,g+1):
        lo_floor=E if t==g else lower[t]
        hi=E-(g-t)
        prefix=[0]
        run=0
        for x in F[t-1]: run+=x; prefix.append(run)
        for V in range(lo_floor,hi+1):
            F[t][V]=prefix[V]  # previous cumulative sum 0..V-1
    C=[[0]*(E+1) for _ in range(g+1)]; C[g][E]=1
    tails=[[0]*(E+2) for _ in range(g+1)]
    tails[g][E]=1
    for v in range(E-1,-1,-1): tails[g][v]=tails[g][v+1]+C[g][v]
    for t in range(g-1,-1,-1):
        nt=t+1; floor_nt=E if nt==g else lower[nt]
        hi_nt=E-(g-nt)
        for V in range(E+1):
            lo=max(V+1,floor_nt)
            C[t][V]=tails[nt][lo] if lo<=hi_nt else 0
        run=0
        for V in range(E,-1,-1):
            run+=C[t][V]; tails[t][V]=run
    assert F[g][E]==C[0][0]
    return F,C,tails,lower

def collisions(g,E):
    F,C,tails,lower=arrays(g,E); K=F[g][E]; out=[]
    for d in range(2,E+1):
        P=0
        for t in range(g):
            nt=t+1; floor_nt=E if nt==g else lower[nt]
            hi_nt=E-(g-nt)
            for V in range(min(d-1,E)+1):
                f=F[t][V]
                if not f: continue
                lo=max(V+1,d,floor_nt)
                if lo<=hi_nt:
                    b=tails[nt][lo]
                    P+=f*b*b
        out.append((d,P))
    out.append((E+1,K))
    return K,out

def logratio(P,K,n):
    # P/(K^2/2^n+K) = P*2^n/(K^2+K2^n).
    return math.log2(P)+n-math.log2(K*K+K*(1<<n))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-g',type=int,default=200)
    ap.add_argument('--max-seconds',type=float,default=600)
    a=ap.parse_args(); assert a.max_g==200
    here=pathlib.Path(__file__).resolve().parent; start=time.monotonic()
    enum_rows={}
    for fn in (here/'depth_exact.tsv',here/'depth_g23.tsv'):
        for line in fn.read_text().splitlines():
            f=line.split('\t')
            if f[0]=='ROW': enum_rows[(int(f[1]),int(f[2]),int(f[4]))]=int(f[5])
    validation=[]; scales=[]
    cases=[(13,21),(14,23),(15,25),(18,29),(19,31),(20,32),(21,34),(22,35),(23,37)]
    for g,E in cases:
        K,rows=collisions(g,E)
        for d,P in rows: assert enum_rows[(g,E,d)]==P,(g,E,d)
        validation.append({'g':g,'E':E,'K':K,'depths_matched':len(rows)})
    for g in (25,30,40,50,75,100,150,200):
        E=(3**g).bit_length(); K,rows=collisions(g,E)
        vals=[(logratio(P,K,d-2),d,P) for d,P in rows]
        lr,dpeak,Ppeak=max(vals)
        n=math.floor(1.5*g); d=n+2
        row=dict(rows)[d]
        kmin=max(0,g+n+1-E)
        M=sum(math.comb(n,k) for k in range(kmin,min(g-1,n)+1))
        lower_num=K*K
        # Exact Cauchy lower ratio using actual K and support upper bound M.
        lower_lr=2*math.log2(K)-math.log2(M)+n-math.log2(K*K+K*(1<<n))
        cycle=math.comb(E-1,g-1)//g
        assert K>=cycle and row*M>=K*K
        scales.append({'g':g,'E':E,'K_log2':math.log2(K),'peak_d':dpeak,
                       'peak_ratio_log2':lr,'peak_ratio':2**lr,
                       'chosen_d':d,'kmin':kmin,'support_M_log2':math.log2(M),
                       'chosen_ratio_log2':logratio(row,K,n),
                       'cauchy_lower_ratio_log2':lower_lr,
                       'cycle_lower_bound_log2':math.log2(cycle)})
        if time.monotonic()-start>a.max_seconds: raise TimeoutError('internal bound reached')
    result={'driver_assertions':'PASS','enumerator_validation':validation,'scales':scales,
            'asymptotic_constants':{'alpha':math.log2(3),
             'family_entropy_rate':math.log2(3)*(-(1/math.log2(3))*math.log2(1/math.log2(3))-(1-1/math.log2(3))*math.log2(1-1/math.log2(3))),
             'support_tail_p':(2.5-math.log2(3))/1.5,
             'collision_excess_rate':0.05282487968648253},
            'elapsed_seconds':time.monotonic()-start}
    (here/'prefix_dp_verdict.json').write_text(json.dumps(result,indent=2)+'\n')
    with (here/'prefix_dp_scale_table.txt').open('w') as f:
        f.write('g E log2K peak_d peak_ratio chosen_d chosen_log2ratio lower_log2ratio\n')
        for x in scales:
            f.write(f"{x['g']} {x['E']} {x['K_log2']:.6f} {x['peak_d']} {x['peak_ratio']:.6f} "
                    f"{x['chosen_d']} {x['chosen_ratio_log2']:.6f} {x['cauchy_lower_ratio_log2']:.6f}\n")
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
