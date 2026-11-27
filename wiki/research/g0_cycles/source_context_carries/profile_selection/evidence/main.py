"""Replay complete finite profile-selection domains and exact native witnesses.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/profile_selection/evidence/main.py

Default and --quick both cover all declared domains. Arithmetic uses Python
integers and Fraction only. Inputs resolve from assets/, products go only to
ignored output/, and every claimed negative finite domain is recomputed.
Expected runtime is a few minutes, dominated by all-shift triple spans and
the independent block coefficient counts. No proof of the ordinary selector,
new verification tier, external source acceptance or Lean result is asserted.
"""
import contextlib
import importlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from locations import ASSETS, OUTPUT
from triple_spans import charge, require, source, fixtures, run_fixture


def read(name):
    return json.loads((OUTPUT/(name+'.json')).read_text())


def retained_witnesses(checker):
    data=json.loads((ASSETS/'native_witnesses.json').read_text())
    def literal(word,states,c):
        require(len(word)==len(states) and min(states)>0 and all(x%2 for x in states),'positive odd input domain')
        require(charge(word,states,3)==[c]*len(word),'retained literal recurrence')
    def profile(word,x,c,h,f,y,u):
        literal(word,x,c); literal(f,y,c)
        require(len(h)==len(word) and min(h)==0,'normalized retained profile')
        require(all(e+h[(i+1)%len(h)]-h[i]==f[i] for i,e in enumerate(word)),'retained height relation')
        require(all(z+v==(yy<<hh) for z,v,yy,hh in zip(x,u,y,h)),'retained literal decoding')
        require(min(u)>=0 and charge(word,u,3)==[c*((1<<hh)-1) for hh in h],'retained integer carry')
        require(min(y)<min(x),'strict retained minimum')
        d=2**sum(word)-3**len(word); total=0; a=0
        for e,hh in zip(word,h): total=3*total+2**a*(2**hh-1); a+=e
        require(c*total%d==0 and c*total//d==u[0],'full determinant payment')
    first=data['eighteen_letter']
    w,x,c,d=source(first['word'])
    profile(w,x,c,first['heights'],first['target_word'],first['target_states'],first['carry'])
    old=data['terminal_source']; new=data['terminal_repair']
    profile(old['word'],old['states'],old['forcing'],new['heights'],new['target_word'],new['target_states'],new['carry'])
    for row in data['fixed_count_minima']:
        literal(row['word'],row['states'],row['forcing'])
    base=data['repeated_source']; counts=Counter()
    for row in data['repeated_targets']:
        n=row['source_laps']
        profile(base['word']*n,base['states']*n,base['forcing'],row['height'],
                row['target_word'],row['target_states'],row['carry'])
        require(len(set(row['target_states']))==len(row['target_states']),'primitive retained return')
        counts[n]+=1
    checker.check('all retained native witnesses and full determinants',counts=={2:23,3:13,4:3})


def run_stage(name,checker):
    begin=time.monotonic()
    print('Running '+name,flush=True)
    saved=sys.argv
    sys.argv=[name+'.py']
    try:
        with (OUTPUT/(name+'.log')).open('w') as log, contextlib.redirect_stdout(log):
            importlib.import_module(name).main()
    finally:
        sys.argv=saved
    checker.check('fresh exact replay: '+name,True)
    print('Completed '+name+' in '+str(round(time.monotonic()-begin,2))+'s',flush=True)


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    retained_witnesses(checker)
    expected={'small122':(1,1),'small11222':(6,6),'one7_two10':(120,120),
              'bad40':(1161,1036),'relation40':(1161,1036),'five17':(1,1),'five13':(1,1)}
    for family_index,mode in enumerate(('ordered','hinges')):
        rows=[]; begin=time.monotonic()
        print('Running complete '+mode+' triple spans',flush=True)
        with (OUTPUT/(mode+'_spans.log')).open('w') as log, contextlib.redirect_stdout(log):
            for case in fixtures(): rows.append(run_fixture(*case,-1,mode,'rooted'))
        (OUTPUT/(mode+'_rooted_-1.json')).write_text(json.dumps(rows,indent=2)+'\n')
        checker.check('all shifts and real coefficients: '+mode,
            {r['name'] for r in rows}==set(expected)
            and all(r['counts']['spans']==expected[r['name']][family_index] for r in rows)
            and all((r['counts'].get('strict_rational',0)>0)==(r['name'] in ('small122','five17')) for r in rows)
            and all(r['counts'].get('strict_native',0)==3 for r in rows if r['name'] in ('small122','five17')))
        print('Completed '+mode+' in '+str(round(time.monotonic()-begin,2))+'s',flush=True)
    stages=('integer_closure','common_height','residue_orbits','binary_profiles',
            'branch_diagnostic','structural_checks','rounding_profiles','rounding_census',
            'peak_profiles','minplus_profiles','native_minima','padding_barrier',
            'repeated_returns','literal_checks')
    for name in stages: run_stage(name,checker)
    expected_closure={'small122':{'strict':6,'nonstrict':6,'height_cap':3},
       'small11222':{'strict':10,'nonstrict':8,'height_cap':3},
       **{name:{'height_cap':18,'nonstrict':3} for name in ('bad40','relation40','one7_two10')},
       **{name:{'nonstrict':3} for name in ('five17','five13')}}
    checker.check('complete declared greedy closure trials',
                  {r['name']:r['counts'] for r in read('integer_closure')}==expected_closure)
    normalized=read('common_height')
    checker.check('complete declared normalized trials',
       {r['name']:r['counts'] for r in normalized}=={
       'small122':{'strict':12,'periodic':3},'small11222':{'strict':18,'periodic':3},
       **{name:{'round_cap':18,'periodic':3} for name in ('bad40','relation40','one7_two10')},
       **{name:{'periodic':3} for name in ('five17','five13')}})
    checker.check('exact class orbit obstruction',all(not m['reachable'] for r in read('residue_orbits') for m in r['memberships']))
    census=read('rounding_census')
    checker.check('complete binary necklace first test through nineteen',census['through_length']==19
        and census['counts']=={'primitive_necklaces':58634,'unit_minimum_above_one':13079,
                              'corridor_exists':13078,'no_binary_profile':1})
    minima=read('native_minima')
    checker.check('complete same-count native minima',
        [(r['forcing'],min(r['source']),r['strict']) for r in minima]
        ==[(14303,385057,False),(355,30449,True),(355,11293,False)])
    repeated=read('repeated_returns')
    checker.check('all smaller integer minima through four laps',
        repeated['odd_minima_checked']==192528 and repeated['maximum_first_return']==68
        and Counter(r['source_laps'] for r in repeated['same_average_returns'])=={2:23,3:13,4:3}
        and [min(r['minimum'] for r in repeated['same_average_returns'] if r['source_laps']==n)
             for n in (2,3,4)]==[186401,209185,145441])
    separate=read('literal_checks')
    checker.check('separate checks cover the full native witnesses and controls',
        separate['repeat_profiles']=={'counts_by_laps':{'4':3,'2':23,'3':13},
        'dyadic_monodromy_checks':97,'two_lap_factor_checks':23}
        and len(separate['literal_controls'])==4)
    return checker.finish()


if __name__=='__main__':
    sys.exit(main())
