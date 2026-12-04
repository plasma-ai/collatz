"""Exact source-flatness, content-transport, lift and terminal checks.

Run from the repository root with uv run --no-sync python <this file>.
Uses retained deterministic generators and adjacent maintained helpers.
Checks remain active under python -O. Finite tests establish no uniform
binary-source exclusion. LLL outputs give upper bounds unless an exact
Gram-Schmidt certificate explicitly establishes the shortest-vector claim.
"""
import contextlib,io,json,runpy,sys
from pathlib import Path
from tools import Checker,evidence_parser

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    here=Path(__file__).resolve().parent
    out=here/'output'
    out.mkdir(exist_ok=True)
    sys.path.insert(0,str(here/'util'))
    with contextlib.redirect_stdout(io.StringIO()):
        for name in ('flatness_checks','balanced_width','generic_height','terminal_margin'):
            runpy.run_path(str(here/'util'/f'{name}.py'),run_name='__main__')
    a=json.loads((out/'flatness_checks.json').read_text())
    b=json.loads((out/'balanced_width.json').read_text())
    g=json.loads((out/'generic_height.json').read_text())
    t=json.loads((out/'terminal_margin.json').read_text())
    c=Checker()
    c.check('full-rank infinite-source gcd plateau', [r['psi_min'] for r in a['small_full_rank_counterexample']['rows']]==[3**11,3**11])
    c.check('ten exact shortest dual certificates',sum(r.get('shortest_certified',False) for r in a['dual_certification'])==10)
    c.check('45 exact fixed-width content transitions',len(a['transition_tests'])==45)
    c.check('155 balanced transitions at fixed originals',sum(len(f['records']) for f in b['families'])==155)
    c.check('six exact Fibonacci unit-index lifts',len(b['fibonacci_unit_lifts'])==6)
    c.check('66 exact primitive-height diagnostics',len(g)==66 and all(isinstance(r,dict) for r in g))
    c.check('nonmonotone completed-clock margin', [r['margin'] for r in t]==[35,38,241,0,0,0,0,0])
    return c.finish()

if __name__=='__main__':
    raise SystemExit(main())
