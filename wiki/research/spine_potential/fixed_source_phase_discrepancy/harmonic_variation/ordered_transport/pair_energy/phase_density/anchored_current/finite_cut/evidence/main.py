"""Check fixed-cut, shadow, block-interface and arithmetic-window witnesses.

The finite domains and limitations are stated in the owning evidence index.
Exact guards and the shared Checker remain active under Python optimization.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

from tools import evidence_parser
from util import arithmetic_boundary, finite_centers, prefix_filters, window_banks
from util.checks import checker


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    for name, module in (("finite_centers", finite_centers), ("window_banks", window_banks),
                         ("arithmetic_boundary", arithmetic_boundary),
                         ("prefix_filters", prefix_filters)):
        capture = StringIO()
        with redirect_stdout(capture):
            module.main()
        (output / (name + ".json")).write_text(capture.getvalue())
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
