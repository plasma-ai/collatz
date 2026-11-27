"""Exact evidence for L2344--L2348 and their source-domain controls.

Default and --quick both replay all 245 rational dual certificates covering
2025 nonempty reset masks, all 26285 finite fringe pairs and seven analytic
tail bases, the 98-case outgoing fringe, 118 retained literal forcing
controls, and named H5/H37/H31/d5/d31 quotient fixtures. Integer/Fraction
arithmetic only. The H31 long return and L328/Rhin theorem remain held
premises; neither is independently reverified. No universal SC/SH claim.
Runtime normally minutes, no optimizer, network or Lean required.
Run from the repository root with uv run --no-sync python -O <this path>.
"""
from fractions import Fraction
from pathlib import Path
import json
import sys
from tools import Checker, evidence_parser


def main() -> int:
    evidence_parser(__doc__).parse_args()
    here=Path(__file__).resolve().parent
    sys.path.insert(0,str(here/'util'))
    sys.set_int_max_str_digits(100000)
    import dual, joint, outgoing, flag_valuations, transport, cyclic, prefix_graph
    checker=Checker()
    data=json.loads((here/'assets/transport_duals.json').read_text())
    certs=dual.check_certificates(data)
    tails=[dual.fringe(h,16 if h<10 else 32) for h in range(4,11)]
    checker.check('complete exact reset coverage',sum(x['masks'] for x in certs)==2025 and sum(x['representatives'] for x in certs)==245)
    checker.check('complete exact forcing-one fringe',sum(x['tested'] for x in tails)==26285)
    checker.check('strict contradiction in all seven cases',all(Fraction(c['exact_lower'])>Fraction(t['uniform_error_upper']) for c,t in zip(certs,tails)))
    controls=json.loads((here/'assets/forcing_controls.json').read_text())['examples']
    rows=[joint.analyse(row['f'],row['cycle']) for row in controls]
    checker.check('joint lattice on literal controls',len(rows)==118 and sum(r['k']>1 for r in rows)==20)
    out=outgoing.main()
    checker.check('outgoing finite fringe and source checks',len(out['fringe'])==98 and out['counts']['equal_prefix_pairs']>0)
    flag=flag_valuations.main()
    checker.check('exact first and last differing flag valuations',flag['pairs']==19969)
    trans=transport.main()
    checker.check('transport and changed-forcing controls',trans['counts']['rational_words']==300 and trans['counts']['ordinary_controls']==118 and trans['counts']['two_flag_checks']==5)
    covers=[([3,3,3,3,3,3,2],['1/5','1/5','0','1/5','1/5','0','1/5'],'2/5'),
            ([3,3,4,4,3,2,2],['1/2','0','0','1/2','0','0','0'],'1/2'),
            ([4,4,3,2,3,3,2],['1/2','0','0','0','1/2','0','0'],'1/2'),
            ([4,4,3,3,3,2,2],['1/2','0','0','0','1/2','0','0'],'1/2'),
            ([5,5,4,3,2,2,2],['0','1/2','0','0','0','0','1/2'],'1/2')]
    for widths,weights,q in covers:
        weights=list(map(Fraction,weights))
        checker.check('seven-column covering '+str(widths),sum(weights)==1 and min(weights)>=0 and all(sum(weights[u] for u in range(7) if (j-u)%7<widths[u])>=Fraction(q) for j in range(7)))
    graphs=prefix_graph.main()
    checker.check('actual integral difference and rational sum remain separate',graphs['rational_sum_control']['cycles'][0]['min_J']=='1' and graphs['ordinary_rejection']['status']=='actual sum is nonintegral')
    correction=cyclic.main()
    checker.check('cyclic quotient fixtures and literal controls',correction['integer_controls']==118 and len(correction['literal_controls'])==7)
    print('Exact masks, fringes, source reconstruction, and retained failures replayed. All-period deductions and source qualifications are in the proofs.')
    return checker.finish()


if __name__=='__main__':
    sys.exit(main())
