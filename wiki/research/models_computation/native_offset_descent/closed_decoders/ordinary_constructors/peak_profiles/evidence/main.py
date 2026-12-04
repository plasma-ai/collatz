"""Exact author evidence for L9716--L9719.

Checks both selected boundary transducers, every production envelope,
rational native fixtures, the normalized coordinate and finite calibration
of the all-parameter selector, and the fifteen-phase anchor bound.
Run from the repository root. Standard-library arithmetic and tools.Checker;
normally under a minute and below 1 GiB. No caches, search logs or private
inputs are read, and no files are written. All checks survive python -O.
Unbounded quantifiers and ordinary recovery are justified in the proofs.
"""

from util import anchors, controls, profiles, selector
from util.checks import CHECK

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for module in (profiles, selector, anchors, controls):
        module.run()
        print(f"{module.__name__}: verified")
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
