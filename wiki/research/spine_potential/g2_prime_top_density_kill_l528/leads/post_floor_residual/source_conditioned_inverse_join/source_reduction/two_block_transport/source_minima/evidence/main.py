"""Recompute finite source, macro, arrival and two-donor tests.

Command: uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/evidence/main.py
Exact integers/Fraction; standard library and tools. About one minute and
under 2 GiB. Full/quick coincide. No finite success supplies a cofinal bound.
"""
import json
import sys
from pathlib import Path
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from arithmetic import replay, word_info, T, product, basepoint, rational_to_integer
from macro_checks import R1, R2
from minima import minima, one_sided_witness
from pair_budget import finite_prefixes, periodic_diagnostics
from translated_donors import screen
from count_drift import close_gap_classes, order_failures
from physical_heads import test

def nearby(c):
    a=json.loads((HERE/'assets/nearby_crossings.json').read_text())
    n=a['n']; word=''.join('110' if b=='0' else '101' for b in a['word'])
    c.check('original finite portfolio word',n==1536626819858427 and len(word)==54 and word.startswith('110'*3))
    c.check('entire original replay',replay(n,word)==a['input_endpoint'])
    c.check('all 64 distinct actual donors',sorted(x['d'] for x in a['crossings'])==list(range(1,65)))
    for row in a['crossings']:
        m=n-row['d']; M,P,C=word_info(row['head'])
        y=replay(m,row['head'])
        c.check('whole donor guard',m==row['m']>0 and (M,P,C)==(row['t'],row['P'],row['C']) and M<=54 and 2**M*y-C==3**P*m)
        c.check('actual budget crossed',y==row['y'] and y*2**M>(n+5)*3**P)
    # A separate same-horizon normalized-order portfolio.
    n=3875130048507; word=''.join('110' if b=='0' else '101' for b in '00000001011011')
    replay(n,word)
    for d in range(1,33):
        x=n;y=n-d;O=P=0;crossed=False
        for _ in word:
            O+=x%2;P+=y%2;x=T(x);y=T(y)
            crossed |= y*3**O>x*3**P
        c.check('nearby prefix-order failure',crossed)
    return len(a['crossings'])

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    c=Checker();report={}
    report['minima']=minima(1,12)
    c.check('exact source minima',[(r['a'],r['b']) for r in report['minima'][2:]]==[(507,73),(3067,73),(23547,73),(57339,73),(220155,73),(319483,2643),(8748027,30110),(8748027,30110),(8748027,30110),(163053563,286390)])
    c.check('minus minima stabilize at 5',all(r['a']==r['b']==5 for r in minima(-1,8)[2:]))
    report['one_sided']=one_sided_witness()
    report['ordering']=order_failures(); report['nearby_classes']=close_gap_classes()
    report['nearby_crossings']=nearby(c)
    report['translations']=screen()
    c.check('nine-translate failure',report['translations']['first_portfolio_failure']['n']==2728853499)
    report['macro']=R1(12,'000000010110')
    c.check('all bounded exact-ratio slopes fail',report['macro']['slopes_with_a_failure']==63 and report['macro']['all_slopes_fail_count']==1 and report['macro']['candidates']==340967)
    report['inherited']=R2()
    c.check('all finite inherited heads',report['inherited']['sources']==160 and report['inherited']['endpoint_hits']==1568)
    report['physical']=test()
    c.check('complete small inverse efficiencies',[r['E'] for r in report['physical']['all_count_four_shadow_test_at_27_time_27']]==['3/2','9/4','1','27/8'])
    report['pair']=finite_prefixes()
    c.check('two-source finite cylinder coverage',report['pair']['words']==131072 and report['pair']['pair_budget_failure'] is None and report['pair']['third_budget_failure'] is None)
    c.check('third-source count loss attained',report['pair']['third_worst'][-1]['loss']==19)
    report['rational_diagnostics']=periodic_diagnostics()
    c.check('finite third-source zero screen',sum(r['total'] for r in report['rational_diagnostics'].values())==2046 and all(r['counts'].get('zero',0)==0 for r in report['rational_diagnostics'].values()))
    first_zeros=0
    for tail in (-7,-5):
        for h in range(3,13):
            for bits in product('01',repeat=h-3):
                z,_,_,_=basepoint('000'+''.join(bits),tail)
                first_zeros += rational_to_integer((z-15)/4)['endpoint']==0
    c.check('finite first-source zero screen',first_zeros==146)
    output=HERE/'output'; output.mkdir(exist_ok=True)
    (output/'checks.json').write_text(json.dumps(report,indent=2)+'\n')
    return c.finish()

if __name__=='__main__':
    raise SystemExit(main())
