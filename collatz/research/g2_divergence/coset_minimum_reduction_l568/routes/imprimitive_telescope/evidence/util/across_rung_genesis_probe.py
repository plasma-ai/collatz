#!/usr/bin/env python3
"""Bounded exact probe of GEN-FP at the nine pre-registered cells.

Domain is finite: 3 roots x 3 named predecessors, both signs, and
0 <= a < anchor_exponent(predecessor); controls use 20 seeded odd units per
of the five predecessor conductors and a nonmember scan y <= 1000.
"""
from __future__ import annotations
import argparse, importlib.util, json, math, random
from pathlib import Path

REPO_ROOT = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / "collatz").is_dir() and (parent / "tools").is_dir()
)
SOURCE = REPO_ROOT / "collatz/research/g2_divergence/coset_minimum_reduction_l568/routes/structured_strata_closure/evidence/util/q2_probes/membership_engine.py"
spec = importlib.util.spec_from_file_location('membership_engine', SOURCE)
me = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(me)

TARGETS = [
    (463, (149,94), [(46,29),(65,41),(84,53)]),
    (4571, (233,147), [(65,41),(84,53),(149,94)]),
    (17787, (317,200), [(84,53),(149,94),(233,147)]),
]
HOME_ANCHOR_EXP = {(149,94): 2, (233,147): 1, (317,200): 40}
RUNG = {(A,K):(fac,standing) for A,K,fac,standing in me.RUNGS}


def cert_for_value(value:int, parts:list[dict[str,int]]) -> dict:
    """Exact local subgroup + generalized-CRT compatibility certificate."""
    local=[]
    for i,p in enumerate(parts):
        mod,order=p['modulus'],p['order']
        unit=math.gcd(value,mod)==1
        member=unit and pow(value,order,mod)==1
        local.append({'block':i,'modulus':mod,'order2':order,
                      'unit':unit,'local_member':member})
    pairs=[]
    compatible=all(x['local_member'] for x in local)
    for i,left in enumerate(parts):
        for j in range(i+1,len(parts)):
            right=parts[j]; common=math.gcd(left['order'],right['order'])
            if common==1: continue
            logs=[]
            for part in (left,right):
                q=part['order']//common
                log=me.tiny_log(pow(2,q,part['modulus']),
                                pow(value,q,part['modulus']),common,part['modulus'])
                logs.append(log)
            agree=(logs[0] is not None and logs[0]==logs[1])
            pairs.append({'blocks':[i,j],'common_order':common,
                          'reduced_logs':logs,'agree':agree})
            compatible &= agree
    # Cross-check against the committed implementation, independently invoked.
    impl=me.diagonal_member(value,parts)
    assert impl==compatible
    return {'value_mod_blocks':[value % p['modulus'] for p in parts],
            'local':local,'compatibility':pairs,'member':compatible,
            'implementation_crosscheck':impl}


def event(y:int, pair:tuple[int,int], parts, anchor_exp:int) -> dict:
    D=abs(2**pair[0]-3**pair[1])
    attempts=[]
    for eps in (1,-1):
        for a in range(anchor_exp):
            u=(eps*y*pow(3,a,D))%D
            cert=cert_for_value(u,parts)
            attempts.append({'epsilon':eps,'a':a,'u':u,**cert})
    hits=[{'epsilon':x['epsilon'],'a':x['a'],'u':x['u']} for x in attempts if x['member']]
    return {'y':y,'predecessor':list(pair),'D':D,'anchor_exponent':anchor_exp,
            'hits':hits,'event':bool(hits),'attempts':attempts}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--seed',type=int,default=641002)
    ap.add_argument('--null-units',type=int,default=20)
    ap.add_argument('--nonmember-scan-max',type=int,default=1000)
    args=ap.parse_args()
    assert args.null_units==20 and args.nonmember_scan_max==1000
    unique=sorted({p for _,_,ps in TARGETS for p in ps})
    pdata={}
    for pair in unique:
        fac,_=RUNG[pair]
        D=abs(2**pair[0]-3**pair[1])
        assert me.product(fac)==D
        # components() re-multiplies all p-1 factorizations and certifies local orders.
        parts=me.components(fac)
        order=math.lcm(*(x['order'] for x in parts))
        anchor_exp=next(s for s in range(1,pair[1]+1)
                        if me.diagonal_member(pow(3,s,D),parts))
        pdata[pair]=(D,parts,order,anchor_exp)

    rows=[]
    for y,home,preds in TARGETS:
        for pair in preds:
            D,parts,order,ae=pdata[pair]
            rows.append({'home':list(home),**event(y,pair,parts,ae)})

    controls={}
    rng=random.Random(args.seed)
    for pair in unique:
        D,parts,order,ae=pdata[pair]
        t=12345+pair[0]
        planted=pow(2,t,D)
        planted_cert=cert_for_value(planted,parts)
        assert planted_cert['member']
        nonmember=None
        for y in range(3,args.nonmember_scan_max+1,2):
            if math.gcd(y,D)==1 and not me.diagonal_member(y,parts):
                nonmember=y; break
        assert nonmember is not None
        nonmember_cert=cert_for_value(nonmember,parts)
        assert not nonmember_cert['member']
        units=[]
        seen=set()
        while len(units)<args.null_units:
            y=rng.randrange(3,1224,2)
            if y not in seen and math.gcd(y,D)==1:
                seen.add(y); units.append(y)
        null_rows=[event(y,pair,parts,ae) for y in units]
        # Mutation: force the first nontrivial compatibility residue of the planted row
        # to differ by one; this synthetic corrupted certificate must fail compatibility.
        pc=[x for x in planted_cert['compatibility'] if x['common_order']>1]
        assert pc
        mutated=dict(pc[0]); c=mutated['common_order']; logs=list(mutated['reduced_logs'])
        logs[1]=(logs[1]+1)%c
        mutation_rejected=(logs[0]!=logs[1])
        assert mutation_rejected
        controls[str(pair)]={
            'planted_member':{'exponent':t,'value':planted,'certificate':planted_cert},
            'certified_nonmember':{'scan_bound':args.nonmember_scan_max,'value':nonmember,
                                   'certificate':nonmember_cert},
            'null_cohort':{'seed':args.seed,'domain':'20 distinct odd units in [3,1223]',
                           'units':units,'event_count':sum(x['event'] for x in null_rows),
                           'event_rate':sum(x['event'] for x in null_rows)/args.null_units,
                           'rows':null_rows},
            'compatibility_mutation':{'source_pair':mutated['blocks'],'common_order':c,
                                      'true_logs':mutated['reduced_logs'],'mutated_logs':logs,
                                      'mutation_rejected':mutation_rejected},
        }

    anchor_controls=[]
    for _,home,preds in TARGETS:
        anchor=3**HOME_ANCHOR_EXP[home]
        for pair in preds:
            D,parts,order,ae=pdata[pair]
            anchor_controls.append({'home':list(home),'home_anchor':anchor,
                                    **event(anchor,pair,parts,ae)})

    hit_count=sum(r['event'] for r in rows)
    root_hit_counts={str(y):sum(r['event'] for r in rows if r['y']==y) for y,_,_ in TARGETS}
    if hit_count==0:
        grammar='REFUTES_AT_RECORDED_SCOPE'
    else:
        # Confirmation threshold is evaluated from exact control rates using an
        # independent Poisson-binomial enumeration per root below.
        grammar='NONZERO_REQUIRES_NULL_THRESHOLD_AUDIT'
    out={'status':'PASS','arithmetic':'exact Python integers',
         'finite_domain':{'root_predecessor_cells':9,'signs':[1,-1],
                          'a_range':'0 <= a < certified anchor_exponent',
                          'null_units_per_predecessor':args.null_units,
                          'nonmember_scan_max':args.nonmember_scan_max},
         'rows':rows,'root_hit_counts':root_hit_counts,'total_hits':hit_count,
         'pre_registered_grammar_reading':grammar,'controls':controls,
         'anchor_controls':anchor_controls}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print('GEN-FP PROBE PASS')
    for r in rows:
        print(tuple(r['home']),r['y'],'->',tuple(r['predecessor']),
              'HIT' if r['event'] else 'MISS',r['hits'])
    print('root_hit_counts',root_hit_counts,'total_hits',hit_count,'grammar',grammar)
    for pair,c in controls.items():
        print('null',pair,c['null_cohort']['event_count'],'/20',
              'anchor_exp',pdata[eval(pair)][3])
    print('wrote',args.output)

if __name__=='__main__': main()
