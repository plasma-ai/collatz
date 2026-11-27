"""Exact author evidence for guarded rank branches, ghost bounds and affine words.

Run from the repository root with:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

The default performs every finite check; there is no reduced mode. Arithmetic
uses Python integers and fractions.Fraction. Dependencies are Python's standard
library, the repository's Checker/evidence_parser API, local util modules, and
assets/endpoint_meetings.json. Expected runtime is under one minute on a modern
CPU with memory below 1 GiB. It writes no results or cached success files.

Checked clauses and exact ranges are described in _index.md. In particular,
all 101 smaller canonical sources at rank 304 are regenerated through their
complete terminating parent traces and their complete raw-T periodic orbits.
General theorems still require the owning mathematical proofs. Finite tests
do not establish eventual coverage, the Collatz conjecture, or review standing.
"""

from tools import evidence_parser

from util.cone_checks import endpoint_cone, finite_clock, native_controls
from util.model import CHECKER, clear_minima
from util.rank_checks import (
    ghosts, inverse_tree_and_spine, local_halves, noncanonical, twin_and_avoidance,
)
from util.word_checks import (
    constant_fibers, first_branch, long_word_family, overflow,
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    groups = (
        ("local half merger", local_halves),
        ("complete twin counterexample and avoidance", twin_and_avoidance),
        ("essential noncanonical branch", noncanonical),
        ("inverse tree and later actual ancestors", inverse_tree_and_spine),
        ("positive/fractional ghost fixtures", ghosts),
        ("constant-fiber recurrence and support holes", constant_fibers),
        ("first actual-parent branch change", first_branch),
        ("long-word twelve-ancestor family", long_word_family),
        ("reserve-overflow and boundary decoders", overflow),
        ("endpoint cone and clock phases", endpoint_cone),
        ("finite-clock obstruction", finite_clock),
        ("native controls", native_controls),
    )
    for name, check in groups:
        try:
            scope = check()
        except Exception as error:
            CHECKER.check(name, False, repr(error))
            print(f"[FAIL] {name}: {error}", flush=True)
        else:
            CHECKER.check(name, True)
            print(f"[ok] {name}: {scope}", flush=True)
        finally:
            clear_minima()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
