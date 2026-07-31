#!/usr/bin/env python3
"""Exact small-j gap-weighted census for the displayed ST-free proxy."""
from __future__ import annotations
import argparse, json, time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--levels',nargs='+',type=int,default=[10,12,14])
p.add_argument('--step-cap',type=int,default=100_000)
p.add_argument('--timeout-seconds',type=int,required=True)
p.add_argument('--output-json',type=Path,required=True)
p.add_argument('--output-table',type=Path,required=True)
a=p.parse_args()
deadline=time.monotonic()+a.timeout_seconds

def guard():
    if time.monotonic()>deadline: raise TimeoutError('whole-run guard hit')
def v2(n): return (n & -n).bit_length()-1
def ceil_log2_pos(n):
    # ceil(log2 n), integer-exact
    return (n-1).bit_length()
def run_segments(values):
    levels=[v.bit_length()-1 for v in values]
    return 0 if not levels else 1+sum(x!=y for x,y in zip(levels,levels[1:]))

def census(j):
    lo,hi=1<<j,1<<(j+1)
    m=j-ceil_log2_pos(j**4)  # ceil(4 log2 j)=ceil(log2 j^4)
    dip_floor=None if m<0 else 1<<m
    total=0; absorbed=0; max_gap=0
    rows=[]
    for x in range(lo+1,hi,2):
        guard()
        t=3*x+1; vv=v2(t); y=t>>vv
        if y>=lo: continue
        g=1; E=vv; vals=[y]
        for _ in range(a.step_cap):
            if y==1:
                absorbed+=1; break
            if y>=lo: break
            t=3*y+1; vv=v2(t); y=t>>vv
            g+=1; E+=vv; vals.append(y)
        else: raise RuntimeError(f'step cap hit j={j} exit={x}')
        if y==1: continue
        assert lo<=y<hi, (j,x,y)
        assert (1<<(E+1))>3**g, (j,x,g,E)
        total+=1; max_gap=max(max_gap,g)
        interior=vals[:-1]
        nondip=(dip_floor is None or all(z>=dip_floor for z in interior))
        chain=run_segments(vals)
        assert chain<=g
        rows.append({'exit':x,'return':y,'gap':g,'E':E,'chain_runs':chain,
                     'nondipping':nondip,'min_interior':min(interior) if interior else None})
    return {'j':j,'m':m,'dip_floor':dip_floor,'windows':total,'absorbed':absorbed,
            'max_gap_all':max_gap,'rows':rows}

complete=[]; status='complete'; error=None
try:
    for j in a.levels: complete.append(census(j))
except Exception as e:
    status='incomplete'; error=f'{type(e).__name__}: {e}'

summary=[]
for c in complete:
    j=c['j']; item={'j':j,'m':c['m'],'dip_floor':c['dip_floor'],'windows':c['windows']}
    for name,pred in {
        'slope_A':lambda g,j=j: 10000*g>6637*j,
        'ceiling_B':lambda g,j=j: g>((6637*j+9999)//10000),
    }.items():
        qual=[r for r in c['rows'] if r['nondipping'] and pred(r['gap'])]
        S=sum(r['gap'] for r in qual)
        Q=Fraction(S*j**3,1<<j)
        maxrow=max(qual,key=lambda r:r['chain_runs'],default=None)
        rawviol=[r for r in qual if 100*r['chain_runs']>66*j]
        plusviol=[r for r in qual if 100*r['chain_runs']>66*j+100]
        item[name]={'qualifying_count':len(qual),'gap_weighted_sum':S,
                    'Q_num':Q.numerator,'Q_den':Q.denominator,'Q_decimal':float(Q),
                    'coefficient_one_bound':S*j**3 <= (1<<j),
                    'max_chain_runs':maxrow['chain_runs'] if maxrow else 0,
                    'max_chain_witness':maxrow,
                    'raw_0p66j_violations':len(rawviol),
                    'plus1_violations':len(plusviol),
                    'low_chain_count':len(qual)-len(plusviol),
                    'high_chain_count':len(plusviol),
                    'high_chain_weighted_sum':sum(r['chain_runs'] for r in plusviol),
                    'first_plus1_witness':plusviol[0] if plusviol else None}
    summary.append(item)

verdict='INCONCLUSIVE'; first_failure=None
if status=='complete' and [c['j'] for c in complete]==a.levels:
    # Run-display witness is decisive under the registered convention.
    for item in summary:
        for name in ('slope_A','ceiling_B'):
            if item[name]['plus1_violations']:
                verdict='DISPLAY-FAILS-AT-j'; first_failure={'j':item['j'],'proxy':name,
                    'kind':'chain-runs','witness':item[name]['first_plus1_witness']}; break
        if first_failure: break
    if not first_failure:
        rising_failure=None
        for name in ('slope_A','ceiling_B'):
            qs=[Fraction(i[name]['Q_num'],i[name]['Q_den']) for i in summary]
            if len(qs)>=3 and qs[0]<qs[1]<qs[2]:
                rising_failure={'j':summary[1]['j'],'proxy':name,'kind':'Q-rises-twice',
                                'Q':[[q.numerator,q.denominator] for q in qs]}; break
        if rising_failure:
            verdict='DISPLAY-FAILS-AT-j'; first_failure=rising_failure
        else:
            noninc=all(all(Fraction(summary[k+1][name]['Q_num'],summary[k+1][name]['Q_den']) <=
                               Fraction(summary[k][name]['Q_num'],summary[k][name]['Q_den'])
                               for k in range(len(summary)-1)) for name in ('slope_A','ceiling_B'))
            all_runs=all(item[name]['plus1_violations']==0 for item in summary for name in ('slope_A','ceiling_B'))
            verdict='DISPLAY-HOLDS' if noninc and all_runs else 'INCONCLUSIVE'
record={'status':status,'error':error,'levels_complete':[c['j'] for c in complete],
        'definition_note':'proxy thresholds and registered chained-run convention; exact Theta unpinned',
        'summary':summary,'verdict':verdict,'first_failure':first_failure}
a.output_json.write_text(json.dumps(record,indent=2)+'\n')
with a.output_table.open('w') as f:
    f.write('j proxy count S Q max_chain low_chain high_chain high_chain_weight coeff1\n')
    for item in summary:
        for name in ('slope_A','ceiling_B'):
            z=item[name]
            f.write(f"{item['j']} {name} {z['qualifying_count']} {z['gap_weighted_sum']} "
                    f"{z['Q_num']}/{z['Q_den']} {z['max_chain_runs']} "
                    f"{z['low_chain_count']} {z['high_chain_count']} "
                    f"{z['high_chain_weighted_sum']} "
                    f"{z['coefficient_one_bound']}\n")
    f.write(f"VERDICT {verdict} {json.dumps(first_failure,sort_keys=True)}\n")
print(json.dumps({k:v for k,v in record.items() if k!='summary'},indent=2))
for item in summary:
    print(item['j'],{name:{k:item[name][k] for k in ('qualifying_count','gap_weighted_sum','Q_num','Q_den','max_chain_runs','low_chain_count','high_chain_count','high_chain_weighted_sum')} for name in ('slope_A','ceiling_B')})
raise SystemExit(0 if status=='complete' else 2)
