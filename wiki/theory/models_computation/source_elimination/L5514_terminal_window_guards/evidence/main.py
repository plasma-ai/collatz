"""Exact author evidence for the odd window and guarded terminal mergers."""
from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parents[5] / "research/models_computation/recursive_source_guards/evidence/util/window.py"
    return run_path(str(helper))["run"]("window")


if __name__ == "__main__":
    raise SystemExit(main())
