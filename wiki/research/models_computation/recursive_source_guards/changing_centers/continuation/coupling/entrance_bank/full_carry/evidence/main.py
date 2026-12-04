"""Author evidence for signed prices, full clocks and inverse components.

Run from the repository root with uv run --no-sync python <this path>.
Expected runtime: under a minute on one CPU and below 1 GiB. All deciding
arithmetic is integral or Fraction. Default coverage is complete: the four
exception controls; deterministic positive inverse replays; odd-reserve
roots and windows; canonical-clock lifts and native guards; every retained
component node and omitted edge; and the early ternary donation. The
universal reductions are separate prose arguments. No test proves every
original pays. No network, private state, scratch file or cached output is
read. Required component inputs are relative to this entry point in assets/.
"""
import json
from pathlib import Path
from tools import evidence_parser
from util.common import CHECKER,need,FIXED
from util import signed_price,odd_reserve,normalization,native
from util import normalization_cover,component,ternary_discount

ASSETS=Path(__file__).resolve().parent/'assets'

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    out=signed_price.check()
    need('full signed-price replay domain',
         (out['checked'],out['with_surplus'])==(6831,1419))
    need('all four excluded core controls',
         [r['c'] for r in signed_price.core_controls()]==[1,5,7,10])
    print('Signed price: actual canonical paths and all four exceptions passed.')
    odd_reserve.control_bounds()
    need('complete twelve odd critical stems',len(odd_reserve.critical_stem())==12)
    windows=odd_reserve.windows()
    wanted=[(-1,0),(-1,0),(-1,0),(7,54),(165,400),(235,552),(513,1166)]
    need('entire exact odd-reserve window table',
         [(r['20']['max_possible_f'],r['14']['max_possible_f']) for r in windows]==wanted)
    endpoints=odd_reserve.nonvacuous_endpoints()
    need('nonvacuous native endpoint coverage',endpoints['counts']=={20:707,14:612})
    for B,e in ((7,0),(7,2),(7,6),(9,2),(9,6),(11,6),(15,6),(21,6),(31,6)):
        row=odd_reserve.search(B,e)
        need('small fixed-excess negative comparison',row['first_paid'] is None)
    print('Odd reserve: roots, ancestor minima, exact windows and native endpoints passed.')
    lifts=normalization.normalization_lifts()
    need('all ten CRT normalization lifts',len(lifts)==10)
    need('named large canonical clock',normalization.canonical_extra(5004844859460)==10)
    fixtures=[normalization.fixture(0,-4,10,61),
              normalization.fixture(187,-4,10,61),
              normalization.fixture(68,-1,10,31),
              normalization.fixture(FIXED,13,1,121)]
    need('native paid guards and actual complement',
         [r['hit'] for r in fixtures]==[61,None,31,121])
    need('fixed complement state',fixtures[1]['state']==(-10,75573))
    need('three exact common signed carries',
         [fixtures[i]['signed_constant'] for i in (0,2,3)]==[
             '399312570031966951','397220071',
             '1648691966868149746225273614651054085'])
    native.algebra()
    print('Canonical clocks, full native control cycles and retained mergers passed.')
    normalization_cover.normalization_counterexample()
    component.ordinary_repair()
    cases=[('boundary_32.json',None,32,288,33,10,81,0),
           ('boundary_64.json',None,64,486,35,12,141,0),
           ('boundary_128.json',None,128,890,41,18,261,0),
           ('boundary_256.json',None,256,1707,43,20,497,0),
           ('original_0_27.json',27,32,248,33,10,71,0),
           ('original_25_6.json',6,32,288,46,23,77,1)]
    for filename,cut,peak,nodes,p,g,canonical,paid in cases:
        cert=json.loads((ASSETS/filename).read_text())
        need('complete component input domain',
             cert['status']=='closed' and cert['original_cut']==cut
             and cert['peak']==peak and cert['nodes']==nodes
             and cert['max_odd']==p and cert['guard_power']==g
             and cert['guard_modulus']==3**g and len(cert['paid'])==paid
             and cert['canonical_count']==canonical)
        expected=(4,-4,0,'') if cut is None else component.original_cut_root(cut)
        need('correct actual root',cert['root']==list(expected))
        component.verify(cert)
        if not paid:
            need('original price itself occurs',
                 any(r['price_sign']==0 for r in cert['canonical_records']))
    print('Normalization omission and all six full component certificates passed.')
    ternary_discount.native_tests()
    ternary_discount.parameter_tests()
    print('Early native donation and exact j=25 mod27 price guard passed.')
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
