"""Exact signed packet checks, finite realizers, barycentric weights and controls.

From the repository root, run uv run --no-sync python followed by this path.
The adjacent index specifies the complete finite domain.  Runtime is a few
seconds.  No quick mode; no external files or packages beyond the repository
harness and the Python standard library.  Infinite estimates are proved in
prose, and no dimension-uniform S-unit theorem is tested or asserted.
"""

from tools import evidence_parser
from util.arithmetic import CHECKER, barycentric, controls, run


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    _, records = run()
    barycentric()
    controls()
    for row in records:
        if row["q"] not in (4, 16, 32, 64):
            continue
        if row["seed_kind"] == "fixed" and row["Y"] != "3":
            continue
        print(
            f"q={row['q']} {row['seed_kind']} {row['mode']}: "
            f"terms={row['terms']} clock={row['precision']}/{row['K']} "
            f"floor_log2_outside={int(row['outside']).bit_length() - 1}"
        )
    print("Fixed seeds and varying finite realizers are separate tests.")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
