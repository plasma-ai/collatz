"""Exact author checks for finite periodic exits and nested original guards."""
from pathlib import Path
from runpy import run_path
from tools import evidence_parser

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parents[5] / "research/models_computation/recursive_source_guards/evidence/util/nested_evidence.py"
    return run_path(str(helper))["run"]()

if __name__ == "__main__":
    raise SystemExit(main())
