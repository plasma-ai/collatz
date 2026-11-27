"""Check transported-source certificates, boundaries and exact failures.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/transported_seed/evidence/main.py

Exact coverage: exponent certificates; valuation progression counts and endpoint
brackets through K=12; 72 finite original-price boundary inventories; retained
small, large, binary and ternary controls; the four-source marginal and complete
[16,32) survivor counterexamples; guarded incoming nu rows with rational fourth
roots and complete tails from depth 64; two-return and every-power failures;
section intertwining on 1043 inputs; full-support and moving all-odd births
through exponent 131; the positive clock and native minus control.
All required domains and witness inputs are literals in the two util modules.
Decisive signs use integers and rational intervals. Floating moments, Fourier
values and sampled ratios are diagnostics, not infinite bounds. Dependencies:
standard library and repository tools. Expected runtime: under one minute,
single-threaded, under 1 GiB. Products go only to ignored output/. Analytic
proofs carry universal claims; the all-horizon norm is not proved by these
checks. Failure remains nonzero under python -O. The default is the full check.
"""

from contextlib import redirect_stdout
from pathlib import Path
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import seed
import section


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    checker = Checker()
    for name, module in [
        ("source certificates and boundaries", seed),
        ("guarded section and certified profiles", section),
    ]:
        try:
            with (output / (module.__name__ + ".jsonl")).open("w") as stream:
                with redirect_stdout(stream):
                    module.run()
        except Exception as exc:
            checker.check(name, False, f"{type(exc).__name__}: {exc}")
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
