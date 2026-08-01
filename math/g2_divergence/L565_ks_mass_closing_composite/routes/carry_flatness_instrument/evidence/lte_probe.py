#!/usr/bin/env python3
"""Exact finite probe of the LTE/two-defect reconstruction posed in FORMULATION."""
import argparse, json, math, pathlib, time
from collections import defaultdict

def v2(n):
    assert n
    return (n & -n).bit_length()-1

NIBBLE_COUNTS = bytes(sum(1 for k in range(4) if (x >> (4*k)) & 15)
                      for x in range(1 << 16))

def nibble_distance(x):
    return (NIBBLE_COUNTS[x & 0xffff]
            + NIBBLE_COUNTS[(x >> 16) & 0xffff]
            + NIBBLE_COUNTS[(x >> 32) & 0xffff]
            + NIBBLE_COUNTS[(x >> 48) & 0xffff])

def enumerate_fibre(g, E):
    M = 1 << E
    inv = pow(3**g, -1, M)
    lower = [0]+[(3**t).bit_length() for t in range(1,g)]
    out=[]
    word=[0]*g
    def rec(t,V,c,packed):
        if t==g:
            assert V==E
            r=(-c*inv) % M
            out.append((r,packed))
            return
        nc=(3*c+(1<<V)) % M
        nt=t+1
        if nt==g:
            if E>=V+1:
                v=E-V
                assert v<16
                word[t]=v
                rec(nt,E,nc,packed | (v << (4*t)))
            return
        lo=max(V+1,lower[nt]); hi=E-(g-nt)
        for nv in range(lo,hi+1):
            v=nv-V
            assert v<16
            word[t]=v
            rec(nt,nv,nc,packed | (v << (4*t)))
    rec(0,0,0,0)
    return out

def forward_decode(r,packed,g,E):
    # The class modulo 2^E has two lifts modulo 2^(E+1); exactly one fixes
    # the parity after the final divided step. Check both rather than assuming
    # the upper lift (an assumption in the old exploratory helper).
    for seed in (r or (1<<E), r+(1<<E)):
        x=seed; ok=True
        for i in range(g):
            want=(packed>>(4*i))&15
            y=3*x+1; got=v2(y)
            if got!=want:
                ok=False; break
            x=y>>got
        if ok: return True
    return False

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-g',type=int,default=14)
    ap.add_argument('--max-b',type=int,default=12)
    ap.add_argument('--max-seconds',type=float,default=300)
    args=ap.parse_args()
    assert args.max_g==14 and args.max_b==12, 'pre-registered range is g<=14,b<=12'
    start=time.monotonic(); cases=[]

    # Audit the identity exactly as written in the plan, and its correct parity split.
    lte=[]
    for u in range(1,args.max_g+1):
        actual=v2(3**u-1)
        stated=2+v2(u)
        corrected=1 if u&1 else stated
        assert actual==corrected
        lte.append({'u':u,'actual':actual,'stated_rhs':stated,
                    'stated_holds':actual==stated,'corrected_rhs':corrected})

    for g,E in ((13,21),(14,23)):
        vals=enumerate_fibre(g,E)
        K=len(vals)
        assert len({r for r,_ in vals})==K
        assert all(forward_decode(r,p,g,E) for r,p in vals[:100])
        bdata=[]
        for b in (8,10,12):
            if b>args.max_b: continue
            groups=defaultdict(list)
            for r,p in vals: groups[r>>(E-b)].append(p)
            total=two=0
            for group in groups.values():
                n=len(group); total+=n*(n-1)//2
                for i in range(n):
                    pi=group[i]
                    for pj in group[i+1:]:
                        if nibble_distance(pi^pj)==2: two+=1
            denom=K*(K-1)//2
            chi=(1<<b)*total/denom
            bdata.append({'b':b,'unordered_bucket_pairs':total,
                          'two_defect_pairs':two,
                          'two_defect_share':two/total if total else 0.0,
                          'chi':chi})
            if time.monotonic()-start>args.max_seconds:
                raise TimeoutError(f'internal {args.max_seconds}s bound reached after g={g},b={b}')
        cases.append({'g':g,'E':E,'K':K,'buckets':bdata})

    stated_failures=[x for x in lte if not x['stated_holds']]
    b12=[b for c in cases for b in c['buckets'] if b['b']==12]
    share_failure=any(x['two_defect_share']<.9 for x in b12)
    falsified=bool(stated_failures) or share_failure
    result={'item':'B','driver_assertions':'PASS',
            'outcome':'falsified-as-probed' if falsified else 'survived-probe',
            'stated_lte_failures':stated_failures,
            'correct_lte':'v2(3^u-1)=1 for odd u; =2+v2(u) for even u',
            'two_defect_90pct_failure':share_failure,'cases':cases,
            'elapsed_seconds':time.monotonic()-start,
            'scope':'LTE-only two-defect reconstruction; general multi-defect k=2 count not tested.'}
    here=pathlib.Path(__file__).resolve().parent
    (here/'verdict.json').write_text(json.dumps(result,indent=2)+'\n')
    with (here/'match_table.txt').open('w') as f:
        f.write('g E K b pairs two_defect share chi\n')
        for c in cases:
            for x in c['buckets']:
                f.write(f"{c['g']} {c['E']} {c['K']} {x['b']} {x['unordered_bucket_pairs']} "
                        f"{x['two_defect_pairs']} {x['two_defect_share']:.9f} {x['chi']:.9f}\n")
        f.write(f"stated_LTE_failures_u={[x['u'] for x in stated_failures]}\n")
    print(json.dumps(result,indent=2))

if __name__=='__main__': main()
