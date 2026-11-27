"""Check the complete finite anchored-current certificates.

The fixed domain is documented in this directory's index: integer crossing
directions, moving masks through 80, complete CDF queries through 120,
three block counterexamples, canonical flux and reached-state seed witnesses,
and original-source/negative-map controls. No all-depth estimate is checked.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

from tools import evidence_parser
from util import certificates
from util.checks import checker

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    capture = StringIO()
    with redirect_stdout(capture):
        certificates.dual_support()
        certificates.anchored_flows()
        certificates.soft_potential()
        certificates.fixed_certificates()
        certificates.original_source_controls()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificates.jsonl').write_text(capture.getvalue())
    return checker.finish()

if __name__ == '__main__':
    sys.exit(main())
