"""Author evidence for the owning claim, using public shared exact checks.

The evidence index lists every source file and finite domain. All checks
survive -O. Default and --quick coincide; expected runtime under a minute.
"""

import importlib.util
import sys
from pathlib import Path

from tools import evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parents[5]
    evidence = (
        root
        / "wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence"
    )
    sys.path.insert(0, str(evidence))
    spec = importlib.util.spec_from_file_location(
        "source_selection_evidence", evidence / "main.py"
    )
    if spec is None or spec.loader is None:
        raise RuntimeError("public source-selection evidence module is unavailable")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run(
        ("commuting_odd_test", "carry_average_test", "paired_word_test", "scope_tests")
    )


if __name__ == "__main__":
    raise SystemExit(main())
