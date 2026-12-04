"""Rebuild exact confined-word maxima and the one-exchange finite certificate."""

import json
from fractions import Fraction as F
from pathlib import Path

from exact_counts import SHI, SLO, bands, exact_words, one_edit

HERE = Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(exist_ok=True)
out = {"log_interval_width_scaled": SHI - SLO, "one_edit": one_edit()}
U1, M1, _ = bands(1, F(1))
_, M8, _ = bands(8, F(1))
if not exact_words(9, F(1)) == 10 > U1[1] * M8[8]:
    raise AssertionError("rigorous_counts.py: obligation at source line 11")
out["product_counterexample"] = {"N9": 10, "U1": U1[1], "M8": M8[8]}
for width in (F(21, 20), F(11, 10)):
    U, M, starts = bands(1200, width)
    small = {n: exact_words(n, width) for n in (4, 8, 12)}
    for n, v in small.items():
        if not M[n] <= v <= U[n]:
            raise AssertionError("rigorous_counts.py: obligation at source line 16")
    if not M[1200] ** 143 < 3**12000:
        raise AssertionError("rigorous_counts.py: obligation at source line 17")
    out[str(width)] = {"U": U, "M": M, "starts": starts, "exact_small": small}
    print(str(width), "starts", starts, "M1200", M[1200], flush=True)
(HERE / "rigorous_counts.json").write_text(json.dumps(out, indent=1) + "\n")
print("one-exchange swaps", out["one_edit"]["tested_swaps"])
