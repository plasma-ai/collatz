"""Exact checks for source quotients, literal dictionaries and their failures.

Every result is recomputed from literal words and declared finite domains.
The ordinary and size-conditioned supplier statements remain open.
"""
import json
from math import gcd

from .core import ASSETS
from .literal import N, D, F, rank, require
from .languages import check_languages
from .modular import verify
from .balanced import cores, all_group_maps, tail_compiler, probe_tail_families, adm
from .adaptive import check_adaptive
from .pulse_counterexample import check_pulse_counterexample
from .distributed import run as distributed
from .block_repair import check_block_repair
from .quotients import describe
from .size_search import construct_cell
from .direct_checks import check_direct


def check_admission_examples():
    w=(1,1,2,2,2,2); target=(1,1,1,1,2,4); classes=set()
    for k in range(4):
        a,b=F(44+59*k,5), F(-153-221*k,5)
        require(N(target)==a*N(w)+b*D(w), 'one-generator conditional identity')
        for h in (2,3):
            require(N(target*h)==a*N(w*h)+b*D(w*h), 'complete repeated identity')
        classes.add(adm(a,b))
    a,b=F(54,5),F(-191,5);target=(1,1,1,1,1,5)
    require(N(target)==a*N(w)+b*D(w), 'fifth admission class')
    classes.add(adm(a,b))
    require(classes==set(range(5)), 'all five admission classes')
    require(35*N(target)==24*N(w)-11*D(w), 'composite admission example')
    require([x for x in range(35) if (11*x+10-x)%35==0]==[6,13,20,27,34],
            'nonidentity composite map has five fixed points')


def check_quotient_domain():
    inputs=json.loads((ASSETS / 'selector_sources.json').read_text())
    words=inputs['retained_selector_sources']
    require(len(words)==len(set(words))==52, 'exact retained source domain')
    rows=[describe(tuple(map(int,w))) for w in words]
    require([r['source'] for r in rows if r['passes_size']]==['12111212221222122'],
            'one weak-size survivor among selected sources')
    require(not any(r['passes_strong_size'] for r in rows), 'no strong-size survivor in selected domain')
    w=tuple(map(int,'12111212221222122'))
    target=(1,2,1,1,1,2,1,2,1,3,1,1,3,2,1,1,3)
    survivor=describe(w)
    require(min(F(v['t']) for v in survivor['valleys'])==F(24625,14303) and
            min(F(v['h']) for v in survivor['valleys'])==F(81913,14303), 'retained positive size witness')
    require(gcd(N(w),D(w))==gcd(N(target),D(w))==355 and
            (len(target),sum(target))==(len(w),sum(w)) and rank(target)<rank(w),
            'displayed exact-gcd survivor target')
    guard=tuple(map(int,inputs['donor_guard_source']))
    require(min(F(N(guard[j:]+guard[:j]),D(guard)) for j in range(len(guard)))==F(6302521,71515),
            'large minimum does not supply the tail-size bound')
    bad=describe(tuple(map(int,inputs['counterexample'])))
    require(bad['G']==200063 and bad['delta']==33587 and
            min(F(v['t']) for v in bad['valleys'])==F(1,33587), 'pulse obstruction outside weak domain')
    runs=inputs['double_one_runs']
    residual=sum(((1,1)+(2,)*n for n in runs), ())
    r=describe(residual)
    require(min(F(v['t']) for v in r['valleys'])==F(104608404338017,267443361963083),
            'double-one residual outside weak domain')
    high=json.loads((ASSETS / 'bounded_word.json').read_text())
    w=sum(((1,1)+(2,)*n for n in high['run_twos']), ())
    q=describe(w)
    require(q['K']==1277 and q['A']==2024 and q['passes_strong_size'],
            'long deletion obstruction remains inside the repaired size domain')
    require(int(min(F(v['t']) for v in q['valleys']))==2369 and
            int(min(F(v['h']) for v in q['valleys']))==15994, 'long source size witness')
    # Its full-identity target is checked by witnesses.check_limitations.
    # No claim about its restricted pulse selector is made here.


def check_extensions():
    print('  symbolic bridges and complete-word language checks', flush=True)
    language=check_languages()['summary']
    require((language['usgh'],language['usgh_positive'],language['usgh_primitive'],language['mixed37'])==
            (4795,4353,4327,1463), 'complete declared language domains')
    require((language['retained_classes'],language['repeated_presentations'],language['retained_accepted'],language['retained_exact'])==
            (206,38,124,122), 'six-map tests on original retained presentations')
    verify()
    check_admission_examples()
    print('  rational pulse counterexample and complete-block repair', flush=True)
    pulse=check_pulse_counterexample()
    require(len(pulse['rotations'])==21 and pulse['rotations'][0]['legal_decreasing_nonbinary']==34586,
            'all rotations of pulse counterexample')
    w=tuple(pulse['source'])
    require(distributed(w)['target'] is None, 'all distributed balanced cores fail admission')
    residual=sum(((1,1)+(2,)*n for n in (1,2,3,3,4,3,4)), ())
    r=distributed(residual)
    require(r['target_gcd']==5 and r['target_rank']==(20,7), 'distributed-core residual repair')
    repaired=check_block_repair()
    require(repaired['prefix_states']==30 and repaired['last_options_examined']==14062 and
            repaired['target_N']==28100648917 and repaired['target_gcd']==200063 and
            repaired['charge']==-8983628952, 'exact complete-block repair witness')
    print('  all-rational finite classification and balanced-core compiler', flush=True)
    record=dict(cores=cores(),group_maps=all_group_maps(),tail_compiler=tail_compiler())
    group=record['group_maps']
    require(group['seed_pairs']==41580 and group['determinant']==-5421600 and len(group['survivors'])==15,
            'complete rational common-map classification')
    require(all(row['fails8'] is None for row in group['survivors']), 'all 128 groups with total two-count eight')
    compiler=record['tail_compiler']
    require(compiler['wrong_class_families']==2598 and all(r['denominator']==25 and r['admission5']==4
            for r in compiler['all_wrong_class']), 'finite balanced-prefix/suffix compiler')
    probe=probe_tail_families(compiler['all_wrong_class'])
    require(probe['phases']=={'[0]':2598} and probe['literal_outputs']==20 and probe['admitted_outputs']==0,
            'phase and complete residual admission tests')
    edges=check_adaptive()
    require(len(edges['edges'])==22 and edges['states']==17 and edges['pruning_rounds']==[1,0,0],
            'specified adaptive 25-forcing repair fails')
    print('  complete-source quotient bounds and all 1144 cell necklaces', flush=True)
    check_quotient_domain()
    selected=construct_cell()
    require(selected['primitive_necklaces']==1144 and selected['size_pass_with_11']==293,
            'whole source-size first-test domain')
    rows=selected['rows']
    require(sum(r['G']>1 for r in rows)==61 and sum(r['strong'] for r in rows)==13,
            'nontrivial-gcd and strong-size subdomains')
    require(all(r['exact_target'] is not None and r['exact_rotation']==0 for r in rows),
            'exact-gcd strict pulse witness at every minimum rotation in finite domain')
    require(sum(r['strong'] and r['G']==1 for r in rows)==11 and
            sum(r['strong'] and r['G']==5 for r in rows)==2, 'strong-size gcd subcounts')
    direct=check_direct(record,selected)
    require((direct['retained_weak'],direct['retained_strong'],direct['size_first_exact_gcd'],direct['size_repaired_exact_gcd'])==
            (0,0,231,293), 'independent complete-source and original-presentation replay')
    print('  finite checks passed; both ordinary supplier gaps remain open', flush=True)
