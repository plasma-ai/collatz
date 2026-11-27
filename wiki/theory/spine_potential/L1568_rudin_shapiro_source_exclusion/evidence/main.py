"""Replay the L1568 polynomial certificate, source prices and controls.

Run from the repository root with uv run --no-sync python and this path.
Uses exact integers and fractions, no external arithmetic package or inputs.
The deterministic run uses exact modular Horner evaluation for long prefixes.
The first source panel has lengths
11*2^n for 0<=n<=5 at all four displayed ratios, in both codings. Every chart
coset is tested at n=0. The written proof, not these samples, supplies all-scale
nonvanishing and the infinite exclusion. The selected minor is also checked at
its first two allowed scales per ratio, up to t=256. The defect and rank-price
checks are
scoped tests of the accompanying repair, not an arbitrary-orbit theorem.
"""

from tools import evidence_parser
from util import prefix_price, rs_check, selected_minor


def main() -> int:
    """Run all exact legs and propagate every failed obligation under -O."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    source = rs_check.main()
    defects = prefix_price.main()
    selected = selected_minor.main()
    print(f'Selected-minor source chains: {selected["finite_source_cases"]}')
    print(f'Selected-minor defect chains: {selected["selected_defect_cases"]}')
    print(f'Finite source chains: {source["finite_source_cases"]}')
    print(f'Finite defect configurations: {defects["defect_tests"]}')
    return rs_check.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
