"""Exact evidence for conductor reach and three binary return languages.

Full deterministic checks: 61 prescribed charts; exact native controls;
retained conductor cancellation; two-block identities; asynchronous buffers;
isolated-one admission and global maximum inequalities; 206 positive finite
packet strings; the 242-phase native exception and all subsets of size <=3;
the explicitly bounded alphabet search and finite graph census through K=15.
Integer/Fraction arithmetic only. Universal claims use the accompanying proofs.
Inputs are retained in assets; all outputs are disposable and freshly generated.
Run: uv run --no-sync python -O followed by this file's repository path.
Expected runtime below two minutes; no external services or private inputs.
"""
from pathlib import Path
import json
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
import reach
import buffers
import pairing
import alphabet
import graph


def retained_values(name):
    fresh=json.loads((HERE/'output'/name).read_text())
    expected=json.loads((HERE/'assets'/name).read_text())
    if name == 'graph_catalogue.json':
        for key in ('base_states','centre_states','centres','coverage'):
            reach.check(fresh[key] == expected[key], 'graph catalogue '+key)
        reach.check(len(fresh['states']) == 1063 and len(fresh['edges']) == 4380,
                    'finite graph dimensions')
        reach.check(len(fresh['new_witnesses']) == 7, 'seven complete path witnesses')
        for item in expected['new_witnesses']:
            w=tuple(item['source']); rot=item['rotation']; w=w[rot:]+w[:rot]
            v=tuple(item['target']); T=tuple(map(reach.F,item['chart']))
            x=reach.data(w)[2]; y=reach.data(v)[2]
            reach.check(T[0]*x[0]+T[1] == y[0], 'retained path boundary')
            source=(); target=(); current=T
            for edge in item['path']:
                start=tuple(map(reach.F,edge['start_chart']))
                end=tuple(map(reach.F,edge['end_chart']))
                u=tuple(edge['source']); z=tuple(edge['target'])
                reach.check(start == current and
                            reach.comp(end,reach.aff(u)[-1]) ==
                            reach.comp(reach.aff(z)[-1],start), 'each retained graph interface')
                source+=u; target+=z; current=end
            reach.check(source==w and target==v and current==T, 'retained full path seam')
            reach.check((graph.primitive(v),max(y)) < (graph.primitive(w),max(x)),
                        'retained original primitive rank')
    else:
        reach.check(fresh == expected, 'retained exact data '+name)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    (HERE/'output').mkdir(exist_ok=True)
    checker=Checker()
    for module,name in ((reach,'reach.json'),(buffers,'buffers.json'),
                        (pairing,'pairing.json'),(alphabet,'alphabet.json'),
                        (graph,'graph_catalogue.json')):
        try:
            module.main()
            retained_values(name)
        except Exception as error:
            checker.check(name,False,str(error))
        else:
            checker.check(name,True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
