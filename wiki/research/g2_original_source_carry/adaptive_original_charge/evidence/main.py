"""Check exact original-source transport, charges and guarded reset words.

The full deterministic run reconstructs positive originals, verifies payment,
all independent cut pairs on the declared finite words, failed size budgets,
boundary and all-step first passages, the reset residue bijections through
precision ten, compressed actual depth witnesses L=1,2,4,6, primitive
original centers, first-reset relative costs, and 102 unchanged-source
finite paths with their product budgets. Larger depths
are residue checks only. All arithmetic obligations use integers or fractions.
The native signed and quinary cycles are replayed. Dependencies are Python's
standard library and tools.Checker. No private files or cached output are read.

From the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py

Expected runtime: a few minutes, single-threaded. This finite evidence does
not certify an infinite positive realization, a divergent source, a global
minimum, a completion rate, or cofinal bounded depth. The accompanying proofs
give the exact infinite parameter statements and their hypotheses.
"""

from tools import evidence_parser

from util import boundary_stopping, core, drawup, first_passage, reset_words, reset_precision, relative_charge, size_charge


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        for module in (core, size_charge, boundary_stopping, first_passage, drawup, reset_words, reset_precision, relative_charge):
            module.main()
    except core.EvidenceFailure as exc:
        print(f'Failed obligation: {exc}')
    return core.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
