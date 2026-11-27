"""Deterministic exact-cofactor checks. Finite domains do not prove universal capture.

Run from the repository root. Full runtime: seconds to about one minute.
Inputs are embedded; outputs are diagnostic only. All failures survive -O.
"""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

UTIL = Path(__file__).resolve().parent / "util"
sys.path.insert(0, str(UTIL))
import affine_lifts
import boundary
import cofactors
import exact_heads as E
import sixth_capture
import smooth_returns
import tail_decision
from compiler import supplier


def check_leg(section, checker):
    capture = StringIO()
    with redirect_stdout(capture):
        if section == "cofactor":
            cofactors.main()
        elif section == "ray":
            for t in range(16):
                for k in range(16):
                    f = "op"+"o"*t+"u"+"o"*k
                    v = E.state(f)
                    cap = 4-t-k
                    H = "V"*k+"U"+"V"*t+"PV"
                    checker.check(f"ray endpoint {t},{k}", E.replay(v,H)==2)
                    checker.check(f"ray lower bound {t},{k}", E.head(v.numerator,v.denominator.bit_length()-1,cap-1) is None)
                    checker.check(f"ray zero exclusion {t},{k}", E.zero_head(v.numerator,v.denominator.bit_length()-1) is None)
        elif section == "capture":
            sixth_capture.main()
        elif section == "tail":
            for Y in (9,41,73,137,169,708585):
                row = tail_decision.decide(Y)
                checker.check(f"tail decision {Y}", (row['nhits']==0)==(Y in (41,137,169,708585)))
                print(json.dumps(row))
        elif section == "lift":
            affine_lifts.lift()
        elif section == "boundary":
            boundary.main()
        elif section == "return":
            smooth_returns.main()
            affine_lifts.rough_unit_test()
            affine_lifts.rough_unit_test(20001,16)
        elif section == "probes":
            runpy.run_path(str(UTIL/'smooth_siblings.py'), run_name='__main__')
            hits = []
            for k in range(25):
                found = None
                for d in range(1,25):
                    found = supplier('u'+'o'*k+'p'*d+'u',1000)
                    if found is not None:
                        f = 'op'+'o'*1000+found['tail']
                        H = found['reset']+'V'*found['tail_V']+found['cycle_finish']
                        checker.check(f"contracting head {k}", E.replay(E.state(f),H)==2 and sum(E.C[c] for c in H)<sum(E.C[c] for c in f))
                        hits.append(k)
                        break
                E.head.cache_clear()
                E.zero_spectrum.cache_clear()
            checker.check("contracting-tail box", hits==[k for k in range(25) if k!=21])
        else:
            raise ValueError(section)
    rows = [json.loads(line) for line in capture.getvalue().splitlines() if line.startswith('{')]
    if section == 'return':
        first, norm, small, large = rows
        checker.check('unit-one return domain', first['checked']==1536 and first['max_return']==[2605,[1,498]] and not first['unresolved'] and {r['n'] for r in first['nondecreases']}=={3,15,51})
        checker.check('normalizer replay domain', norm['literal_checks']==398)
        for row,count in ((small,6630),(large,340014)):
            checker.check(f'cofactor return domain {count}', row['checked']==count and row['failures']==4 and not row['unresolved'] and not row['high_weight_failures'] and {r['n'] for r in row['first_failures']}=={3,7,15,51})
    if section == 'probes':
        checker.check('smooth-owner domain', len(rows)==32 and [r['r'] for r in rows if r['potential_defect']!=0]==[1,3,5] and max(r['post_packet_time'] for r in rows)==163)
    if section == 'lift':
        checker.check('fixed suffix cutoff', rows[0]['last_possible_packet_r']==79 and rows[0]['literal_lifts']==7)
    if section == 'boundary':
        checker.check('boundary domain', rows[0]['checked']==25047 and {r['n'] for r in rows[0]['same_unit']}=={1,3,6,9,18})
        checker.check('two-row offset domain', rows[-1]['checks']==1040)
    if section == 'cofactor':
        checker.check('cofactor root and successor domains', len(rows[1]['rows'])==24 and rows[3]['eta_low32']==1120710636)
    checker.check(section+' exact checks completed', True)
    print(section+': exact checks completed; finite coverage only')


def main():
    parser = evidence_parser(__doc__)
    choices = ['cofactor','ray','capture','tail','lift','boundary','return','probes']
    parser.add_argument('--section', choices=['all',*choices], default='all')
    args = parser.parse_args()
    checker = Checker()
    for section in choices if args.section=='all' else [args.section]:
        try:
            check_leg(section,checker)
        except Exception as error:
            checker.check(section+' completed without an unresolved obligation', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
