"""Regenerate the supported interface and replay both complete preparations.
From repository root: uv run --no-sync python -O and this path.
Default and --quick both rebuild45305 enclosing triples and replay the21-
and18-exchange witnesses; about90 seconds, one thread. Exact Python arithmetic.
The bank generator is retained under L12992; its enclosure uses L13004.
The explicit ratios are checked by a separate affine-row implementation;
the discovery search is not required. No saved bank or PASS output is input.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json,runpy,sys
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker();out=HERE/'output';out.mkdir(exist_ok=True)
    try:
        with (out/'checks.log').open('w') as log,redirect_stdout(log):
            runpy.run_path(str(HERE/'util/supported_interface.py'),run_name='__main__')
            sys.path.insert(0,str(HERE/'util'))
            import preparation_replay as rp
            long=rp.SPEC[:]
            short=[edge for edge in long if edge[0]<=112]
            short += [(t,2**19,3**12) for t in range(113,118)]
            short += [(123,10460594176,10460353203),(124,240973,10460594176),
                      (125,10460594176,240973)]
            for label,spec,end,count in [('long',long,124,21),('short',short,126,18)]:
                rp.OUT=out/label;rp.SPEC=spec;rp.TERMINAL=end;rp.main()
                result=json.loads((rp.OUT/'replay_preparation.json').read_text())
                rp.require((result['edges'],result['distinct_originals'],result['terminal'])
                           ==(count,count,end),'declared schedule scope')
    except Exception as exc:
        checker.check('declared_exact_obligations',False,str(exc))
    else:
        checker.check('declared_exact_obligations',True)
    return checker.finish()


if __name__=='__main__':raise SystemExit(main())
