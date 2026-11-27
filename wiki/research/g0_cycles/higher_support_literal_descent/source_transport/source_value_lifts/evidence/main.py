"""Replay all source-value lift evidence with exact arithmetic.

Run from the repository root with uv run --no-sync python -O <this path>.
Requires the repository Python environment; expected runtime seconds to tens
of seconds. Full finite scopes and limitations are in the evidence index.
"""
from pathlib import Path
import importlib
import json
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    output = args.outdir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    span = importlib.import_module("span_search")
    data = {name: span.search(*spec) for name, spec in span.NAMED.items()}
    (output / "span_search.json").write_text(json.dumps(data, indent=2))
    retained = {"retained": span.search(*span.NAMED["retained"], L=24)}
    (output / "retained_span.json").write_text(json.dumps(retained, indent=2))
    repairs = importlib.import_module("span_repairs")
    repairs.HERE = output
    (output / "span_repairs.json").write_text(json.dumps(repairs.run_repairs(), indent=2))
    repairs.coverage()
    for name in ("support_census", "value_bands"):
        module = importlib.import_module(name)
        module.HERE = output
        module.main()
    for name in ("span_search", "retained_span", "span_repairs", "coverage", "support_census", "value_bands"):
        expected = json.loads((HERE / "assets" / (name + ".json")).read_text())
        actual = json.loads((output / (name + ".json")).read_text())
        checker.check(name + " exact inputs, coverage and outputs", actual == expected)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
