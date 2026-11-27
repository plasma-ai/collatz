"""Reconstruct the complete3177-step positive trajectory and all root payments.
From repository root: uv run --no-sync python -O and this path.
Default and --quick have identical coverage; usually under a few seconds.
Exact integers and standard library; arithmetic helper is retained under
L13005. The no-edge conclusion consumes L13004's separately replayable
continued-fraction certificate. No divergent source is tested.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    try:
        with (out/'checks.log').open('w') as log,redirect_stdout(log):
            ns=runpy.run_path(str(ROOT/'wiki/theory/g2_divergence/L13005_canonical_native_endpoint_prices/evidence/util/native_checks.py'))
            result=ns['dead_root_checks']()
            (out/'dead_root.json').write_text(json.dumps(result,indent=2)+'\n')
    except Exception as exc:
        checker.check('declared_exact_obligations',False,str(exc))
    else:
        checker.check('declared_exact_obligations',True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
