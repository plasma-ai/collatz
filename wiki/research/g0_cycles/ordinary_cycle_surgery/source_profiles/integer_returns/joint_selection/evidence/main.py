"""Replay joint near-return windows and their exact native obstructions.

Command from the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/evidence/main.py

The default check covers the complete 34-cell native rank-floor reduction,
4465 high-cut words, all bounded dilation seeds justified by the height
cutoff, exact prefix windows, two explicit 306-row words, all 471420
shortcut affine forms, all cuts of three binary block sources, and the
signed, multiplier-five and ordinary-base controls. The raw signed-seed
leg exhausts three explicitly generated 306-row sources at their proved
finite period bounds. Inputs are the two local JSON witnesses and the
neighboring integer_returns/evidence/assets/escape_flux_inputs.json.

Only exact Python integers and fractions are used. Helpers raise on every
failed obligation, including under -O; the repository Checker aggregates
the legs. No optimizer, cached search result or external service is used.
Single threaded, below 2 GiB; normally under two minutes. There is no quick
mode. The written proofs justify the infinite reductions; these finite
checks do not prove ordinary source selection or L526.
"""

from __future__ import annotations

import contextlib
import io
import sys
from time import perf_counter

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util import binary_blocks, joint_windows, raw_seeds, scalar_floor


def main():
    args = evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=getattr(args, "quiet", False))
    started = perf_counter()
    cases = [
        ("native_floor_and_literal_controls", scalar_floor.main),
        ("joint_windows_and_all_phase_forms", joint_windows.main),
        ("normalized_binary_blocks", binary_blocks.main),
        ("complete_raw_signed_seed_failures", raw_seeds.main),
    ]
    for label, check in cases:
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                check()
            checker.check(label, True)
            print(transcript.getvalue().strip())
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
    print(f"elapsed seconds: {perf_counter()-started:.1f}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
