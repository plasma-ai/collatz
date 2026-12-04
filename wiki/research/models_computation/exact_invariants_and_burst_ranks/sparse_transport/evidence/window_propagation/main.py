"""Exact evidence for signed propagation, source-line costs, rank and gluing.

Checks the same four complete positive originals and their companions, a
retained full integer annihilator basis, expanding primitive carries, separate
prime boundaries, block and repetition identities, the modulo-89 rank witness,
quadratically delayed binary-recurrence failure, native modular cofactors,
source-line covariance, primitive gluing content and the enlarged-alphabet
control. The finite-height, rational-rank and incompatibility theorems rest
on the written proofs; no asymptotic selector is established by these tests.

Inputs: assets/witnesses.json; sibling windows/assets/actual_sources.json;
sibling windows/util/codewords.py and arithmetic/util/balanced.py.
Arithmetic: exact integers and rational numbers; dependencies are the declared
repository environment, python-flint, and tools.Checker. Both modes run the
full finite domain. Expected runtime: a few seconds on an ordinary host.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_propagation/main.py
"""
from pathlib import Path
import sys
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))


def main():
    evidence_parser(__doc__).parse_args()
    import propagation
    import rank_and_gluing
    propagation.run()
    rank_and_gluing.run()
    print('Scope: retained finite witnesses and controls; all-height source-line escape and full positive residual energy remain open.')
    results = [propagation.CHECKER.finish(), rank_and_gluing.CHECKER.finish()]
    return int(any(results))


if __name__ == '__main__':
    raise SystemExit(main())
