"""Exact evidence for L12181--L12183 and the ordinary-head research tests.

From the repository root:
uv run --no-sync python -O wiki/research/minimum_source_descent/ordinary_heads/evidence/main.py

Checks complete BAB/ABAB entrances and original prices; native three-minus
and five-plus controls; finite scale-state graphs derived by the deposit
wall; direct core-word decodes through length 14; exact kernel inequalities
through six forced odds; fixed-depth grouped collapse histories; all strict
heads through the forced-odd cut at eight specified own/F anchors; and the
stated finite cut-count and two-group tests. The default runs every leg.
--quick omits only the 16-block energy and bounded two-group diagnostics.

Arithmetic is Python integer/Fraction. Dependencies are the repository tools
and local helper modules. Three local assets retain exact word inputs,
expected cut counts, head witnesses and finite graph data, not saved success
logs. Outputs go only to the ignored local output directory. Full mode takes
seconds on a typical workstation. State-cap exhaustion is a failure of a claimed complete check.
These are author checks; infinite reductions are on the claim pages. No
finite rate proves E_min9, H1 DOMAIN, a residual measure or ordinary incidence.
"""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser
from util import checks, cut_counts, early_heads, group_repair, local_f, scale_graph, words

HERE=Path(__file__).resolve().parent


def require(value,detail):
    if not value:
        raise ValueError(detail)


def graph_checks():
    scale_graph.main()
    got=json.loads((HERE/'output/scale_graph.json').read_text())
    expected=json.loads((HERE/'assets/mixed_graphs.json').read_text())
    require(got==expected,'complete derived finite state and transition tables')
    signatures=[[(g['p'],g['q'],c['states'],c['labels'])
                 for g in row['graphs'] if g['q']>1
                 for c in g['recurrent_components']] for row in got]
    require(signatures==[[(1,7,[2],['010']),(17,7,[-1],['010'])],
                         [(19,5,[-1],['01110110'])]],
            'all nontrivial-core recurrent components have the stated single input label')


def entrance_checks():
    local_f.main()
    data=json.loads((HERE/'output/local_f.json').read_text())
    require([r['ordinary_histories'] for r in data]==[1530,1530],
            'all earlier words through seven blocks, two lookaheads, three ordinary lifts')


def early_checks():
    expected=json.loads((HERE/'assets/early_heads.json').read_text())
    output=[]
    for row in expected:
        got=early_heads.test(row['word'],row['tag'])
        require(got['status']=='complete','finite strict-head search must complete')
        heads=[{k:h[k] for k in ('j','length','count','head','price','offset')}
               for h in got['heads']]
        require(heads==row['heads'],f"complete cut-head data for {row['word']} into {row['tag']}")
        output.append(got)
    require(len(output)==16,'eight finite prefixes with own and F targets')
    (HERE/'output/early_heads.json').write_text(json.dumps(output,indent=2)+'\n')


def cut_checks():
    require(cut_counts.small_checks()==654,'direct stopped-word recurrence comparisons')
    data=json.loads((HERE/'assets/cut_words.json').read_text())
    require(data['extra']==8 and len(data['rows'])==16,'declared sixteen-word finite scope')
    for row in data['rows']:
        for expected in row['checkpoints']:
            k=expected['blocks']
            bits=''.join('110' if b=='A' else '101' for b in row['word'][:k])
            got=cut_counts.analyze(bits,8,1800000)
            require(got['status']=='complete','finite cut count must complete')
            actual=dict(blocks=k,**{f:got[f] for f in expected if f!='blocks'})
            actual=json.loads(json.dumps(actual))
            require(actual==expected,f'exact head-length counts through block {k}')


def group_checks():
    rows=[]
    for K,counts,seconds in ((16,[3992,3496],[90,0]),(24,[6240,5264],[138,0])):
        for index,alphabet in enumerate((['010','0110110'],['01110110','01011110'])):
            got=group_repair.scan(alphabet,K,97)
            require(got['entry_tests']==counts[index],'all declared contracting core entries')
            require(got['second_tests']==seconds[index],'all admitted longer second groups')
            require(len(got['first_heads'])==[6,0][index] and not got['two_stretch'],
                    'only the single-010 first heads and no two-stretch continuation')
            rows.append(got)
    (HERE/'output/group_repair.json').write_text(json.dumps(rows,indent=2)+'\n')


def main():
    args=evidence_parser(__doc__).parse_args()
    (HERE/'output').mkdir(exist_ok=True)
    checker=Checker()
    legs=[('complete short F entrances and native original prices',entrance_checks),
          ('derived finite scale graphs and recurrent component classification',graph_checks),
          ('direct deposits, kernel bounds, grouped positive classes and native cycles',checks.main),
          ('all word-determined strict heads at the stated finite targets',early_checks)]
    if args.quick:
        print('Reduced coverage: sixteen-word cut census and two-group diagnostics omitted.')
    else:
        legs.extend([('complete sixteen-word finite energy counts',cut_checks),
                     ('two-group escape diagnostics at K=16 and K=24',group_checks)])
    for name,run in legs:
        start=time.monotonic()
        capture=io.StringIO()
        try:
            with redirect_stdout(capture):
                run()
        except Exception as exc:
            checker.check(name,False,f'{type(exc).__name__}: {exc}')
            print(capture.getvalue()[-2500:])
        else:
            checker.check(name,True)
        print(f'    elapsed {time.monotonic()-start:.2f}s',flush=True)
    try:
        words.follow(2,'1')
    except ValueError:
        rejected=True
    else:
        rejected=False
    checker.check('wrong parity still fails under optimization',rejected)
    return checker.finish()


if __name__=='__main__':
    sys.exit(main())
