"""Complete finite obligations and native controls for L2458.

Default and --quick have identical scope. Expected runtime: a few seconds.
The universal statements are proved in the owning proof, not inferred from
a finite cutoff. All checks remain active under optimized Python.
"""
from pathlib import Path
from runpy import run_path
from tools import evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    helper = Path(__file__).resolve().parents[5] / 'wiki/research/g0_cycles/integral_return_folding/evidence/util/return_certificates.py'
    return run_path(str(helper))['verify']('universal')


if __name__ == '__main__':
    raise SystemExit(main())
