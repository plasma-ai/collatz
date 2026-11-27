"""Optional finite explorations surrounding the complete-block construction.

This preserves the specified failed-form and calibration experiments. It writes
only ignored output, makes no universal inference and is not an independent
review. --mode all runs every exploration; narrower modes name their scope.
"""

# ruff: noqa: E402
from pathlib import Path
import argparse
import json
import sys
from tools import Checker

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import bootstrap as B
import finite_prefix
import hankel_lifts
import period_products
import automatic_period
import chain_loss
import height_loss
import plateau_blocks


def read(name):
    return json.loads((B.OUT / name).read_text())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--mode",
        required=True,
        choices=["prefix", "hankel", "periods", "loss", "blocks", "all"],
    )
    mode = parser.parse_args().mode
    c = Checker()
    if mode in ("prefix", "all"):
        finite_prefix.realizer()
        finite_prefix.size_tests()
        c.check(
            "one finite integer at three cuts",
            len(read("realizer.json")["fixed_realizer"]) == 3,
        )
    if mode in ("hankel", "all"):
        finite_prefix.hankel()
        hankel_lifts.run()
        c.check("Hankel window coverage", len(read("hankel.json")) == 120)
    if mode in ("periods", "all"):
        period_products.run()
        automatic_period.run()
        c.check(
            "stationary product samples",
            len(read("period_products.json")["products"]) == 24,
        )
        c.check("automatic periodic samples", len(read("automatic_period.json")) == 5)
        # Check the broken stationary identity directly, without sample inference.
        c.check("nonstationary coefficient counterexample", 24 - 6 * 6 + 8 == -4)
    if mode in ("loss", "all"):
        chain_loss.run()
        height_loss.run()
        d = read("sigma_full.json")
        c.check(
            "complete specified finite-chain domain",
            (d["seed_count"], d["chain_count"], d["certified_finite_linear_A"])
            == (12306, 3493895, 9),
        )
    if mode in ("blocks", "all"):
        for kind in ("tm", "log", "logburst"):
            plateau_blocks.run(kind, 800)
    c.check("construction checks", B.CHECKS.finish() == 0)
    return c.finish()


if __name__ == "__main__":
    raise SystemExit(main())
