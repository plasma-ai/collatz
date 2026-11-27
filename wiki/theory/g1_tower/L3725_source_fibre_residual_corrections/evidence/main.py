"""Replay complete fibre, two-path and residual corrections from exact coefficients.

From the repository root run uv run --no-sync python and this path.
Allow ten minutes, one thread and 4 GiB. Default and --quick have identical
coverage. All coefficient witnesses are retained; the checker performs exact
integer convolutions, gradients and residual enclosures without running a
floating optimizer. The finite tests make no cofinal H1 assertion.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from replay import c,checker,require,fibre_case,circuit_case,residual_trial


def main():
    evidence_parser(__doc__).parse_args()
    bases={};circuits={}
    expected={(3,1,9):[11,14],(3,1,27):[20,40,60],(3,1,65535):[23,40],
              (3,-1,5):[12,24],(5,1,13):[14,28]}
    for path in sorted((HERE/'assets').glob('full_fibres_*.json')):
        data=json.loads(path.read_text());key=(data['a'],data['c'],int(data['n']))
        require(key in expected and [r['N'] for r in data['cuts']]==expected[key],'prescribed fixed-source cuts')
        bases[key]=fibre_case(data)
    require(set(bases)==set(expected),'all five source/control families')
    for n in [9,27]:
        data=json.loads((HERE/f'assets/circuits_{n}.json').read_text())
        circuits[3,1,n]=circuit_case(data,bases[3,1,n])
    residuals=json.loads((HERE/'assets/residuals.json').read_text())
    require(len(residuals)==7,'seven declared full residual repairs')
    for row in residuals:
        key=(row['a'],row['c'],int(row['n']))
        collection=circuits if row['seed']=='circuits' else bases
        residual_trial(collection[key][row['N']],row)
    for n,a,toll,period in [(5,3,-1,3),(13,5,1,7)]:
        for seed in bases[a,toll,n].values():
            require((period,c.ONE) in seed['keys1'],'periodic seed retained in fibre space')
            p={(0,c.ONE):1,(period,c.ONE):-1}
            products=[c.multiply(P,p) for P in seed['pair']]
            require(sum(c.dot(U,U) for U in products)==24,'both periodic control norms')
    print('All retained corrections, finite-minimum intervals, complete returns and controls passed.')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
