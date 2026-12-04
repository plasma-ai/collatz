"""Exact author evidence for source-conditioned carries and L9720--L9722.

Reconstructs the selected native row, symbolic infinite terminal family,
eighteen finite source escapes, forty ordinary finite residue fixtures,
arithmetic counterexamples, and seven literal finite carry graphs. Graph
checks include every supplied branch, source-window overlap, native guards,
counts, complete-height envelopes, and cycle potentials or recurring-component
height failure. These finite graphs supply no ordinary-cycle coverage.

Run from the repository root; standard-library exact arithmetic and tools.
Normally under one minute and 1 GiB. Reads only sibling assets, writes nothing,
and keeps every obligation active under python -O. Infinite statements use the
separate prose proofs; this is neither independent review nor a proof of L526.
"""

from util import arithmetic, certificates, graphs
from util.checks import CHECK

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for module in (arithmetic, certificates, graphs):
        module.run()
        print(f"{module.__name__}: verified")
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
