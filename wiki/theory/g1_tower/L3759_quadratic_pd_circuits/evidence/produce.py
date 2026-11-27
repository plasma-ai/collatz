"""Optional sampled full prices; not certified Haar inequalities.

Run with uv run --no-sync python from the repository root. Replays two
2^17-point source-97 fits and one 2^15-point source-871 fit, retaining each
full following return. Uses NumPy/SciPy through the L3755 conditional driver.
Set BLAS/OMP threads to one. Products go to ignored output/.
Sample centering is not a certificate of the true Haar normalization.
"""

import importlib.util
import json
from pathlib import Path


def main():
    home = Path(__file__).resolve().parent
    source = home.parents[1] / "L3755_joint_prices_and_signed_relations/evidence/util/conditional.py"
    spec = importlib.util.spec_from_file_location("conditional_price_probe", source)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows = [module.case(97, 3, 1, 12, 17, seed, {5, 6, 8, 12}) for seed in (1901, 1902)]
    rows.append(module.case(871, 3, 1, 33, 15, 1903, set()))
    out = home / "output"
    out.mkdir(exist_ok=True)
    (out / "sampled_prices.json").write_text(json.dumps(rows, indent=2) + "\n")
    print("Exploratory samples only; no certified Haar bound or normalization.")


if __name__ == "__main__":
    main()
