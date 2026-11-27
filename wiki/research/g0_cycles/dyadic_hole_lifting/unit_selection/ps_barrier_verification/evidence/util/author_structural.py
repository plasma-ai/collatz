"""Run only the additional structural samples named in frozen L2320.

The separate author --quick run covers the other selected author checks.
This runner is reproduction, not an independent mathematical derivation.
"""

from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(sys.argv[1]) / "util"))
import forms  # noqa: E402
import structural  # noqa: E402
from checks import CHECKER, require  # noqa: E402

source = forms.source(1)
wide = structural.wide_test(source, 12000)
narrow = structural.narrow_test(source, 1000)
require(wide["wide"] == 23935, "frozen wide sample count")
require(wide["narrow"] == 65, "frozen complementary narrow count")
require(narrow["two_regions"] == 168, "frozen two-region sample count")
require(
    narrow["nonzero_by_three_valuation"] == 107,
    "frozen opposite-sign nonvanishing count",
)
print(json.dumps({"author_wide": wide, "author_narrow": narrow}, sort_keys=True))
raise SystemExit(CHECKER.finish())
