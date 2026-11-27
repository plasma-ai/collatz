"""Exact author evidence for the owning guarded construction."""
from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parents[5] / "research/models_computation/recursive_source_guards/evidence/util/coverage.py"
    return run_path(str(helper))["run"]("compiler")


if __name__ == "__main__":
    raise SystemExit(main())
