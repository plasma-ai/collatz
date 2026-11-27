# ruff: noqa: E402
"""Exact evidence for signed resets, halving packets and local sign failures.

Command: uv run --no-sync python -O followed by this file's repository path.
Arithmetic: integers and Fraction rationals; no numerical quadrature.
Checks the original source26 reset certificate through degree24, source81
and the explicit384-term formal reassociation certificates, actual paired
transport including terminals on twelve source/control prefixes, and the
two stated collision witnesses. Dependencies: Python and repository tools.
Expected runtime: a few minutes; --quick retains all
obligations. Optional --outdir writes disposable details. No cached result,
private path or external data is read. Finite checks supplement author
proofs; they do not prove the open amortized supplier or independent standing.
"""
from pathlib import Path
from fractions import Fraction
import json
import sys
from tools import Checker, evidence_parser
sys.path.insert(0,str(Path(__file__).resolve().parent/'util'))
import reset_checks
import packet_checks


def main():
    parser=evidence_parser(__doc__)
    parser.add_argument('--outdir',type=Path)
    args=parser.parse_args()
    checker=Checker();records={}
    try:
        records['resets']=reset_checks.run()
        source=next(row for row in records['resets'] if row.get('n')==26 and row.get('N')==8)
        cert=source['center20_r2']
        checker.check('exact covariance and complete reset certificates',
            Fraction(cert['lower'])>Fraction(13,10000) and
            Fraction(cert['upper'])<Fraction(133,100000) and
            Fraction(cert['reset_upper'])<-Fraction(1,5000))
        records['packets']=packet_checks.run()
        packets=records['packets']
        checker.check('packet identities, true weight transport and sign witnesses',
            len(packets['pairing_tests'])==12 and
            packets['certificate']['energy_Z']==388 and
            packets['certificate']['energy_U']==384 and
            packets['formal_controls'][-1]['energy_difference']==-17088)
        for n,t,g,h,expected in [(27,29,26,5,(566,479,122,35)),
                                 (2430,7,73,2,(13850,10388,4616,1154))]:
            xs=packet_checks.orbit(n,3,1,t+g+h)
            values=(xs[t],xs[t+h],xs[t+g],xs[t+g+h])
            checker.check(f'original collision witness {n}',values==expected and
                          values[1]-values[0]==values[3]-values[2])
    except Exception as exc:
        checker.check('all required obligations completed',False,str(exc))
    if args.outdir is not None:
        args.outdir.mkdir(parents=True,exist_ok=True)
        (args.outdir/'checks.json').write_text(json.dumps(records,indent=2)+'\n')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
