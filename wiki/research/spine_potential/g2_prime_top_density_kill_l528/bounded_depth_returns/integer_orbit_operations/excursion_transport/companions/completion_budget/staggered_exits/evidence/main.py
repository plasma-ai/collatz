"""Exact finite evidence for staggered depth exits.

From the repository root: uv run --no-sync python -O <this evidence/main.py>.
Full default: local selectors, two inverse censuses, engineered delays,
density inequalities, recharge controls, full-price words and original-source
word replay. Integer/Fraction arithmetic; no cofinal supplier is asserted.
"""
import contextlib
import importlib
import io
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/"util"))


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = HERE/"output"
    output.mkdir(exist_ok=True)
    expected = dict(local_odd_bound=65536, inverse_odd_bound=2048,
                    large_sample_count=4096, large_seed=5284560,
                    large_parameter_bits=48, inverse_depth_cap=128,
                    inverse_vertex_cap=1000000, envelope_state_bound=200,
                    weighted_levels=80, engineered_r=[1,9,17,33,65,129,257,513],
                    price_r=[10,12,16,24,32,40,64,96,128],
                    recharge_r=[1,2,3,4], live_recharge_r=[6,8,12])
    if not checker.check("complete input domain",
                         json.loads((HERE/"assets/coverage.json").read_text()) == expected):
        return checker.finish()
    params = json.loads((HERE/"assets/large_parameters.json").read_text())
    if not checker.check("retained sampled parameter domain",
                         len(params) == 4096 and len(set(params)) == 4096
                         and all(0 < q < 2**48 and q % 2 for q in params)):
        return checker.finish()
    modules = (
        ("direct_depth_local_test", "all small ordinary direct selectors"),
        ("direct_depth_inverse_stress", "complete small inverse trees"),
        ("direct_depth_inverse_stress_large", "retained large-root inverse trees"),
        ("direct_depth_engineered", "eight engineered delayed exits"),
        ("depth_forest_potential", "exact density potential and level recursion"),
        ("depth_forest_arithmetic", "ordinary ternary recharge controls"),
        ("depth_price_roundtrip", "complete literal affordable price words"),
        ("depth_price_pole_check", "retained original-source word credits"),
    )
    for module_name, label in modules:
        try:
            local = importlib.import_module("direct_depth_local_test")
            local.cache.clear()
            local.cache.update({1: 3, 2: 1})
            module = importlib.import_module(module_name)
            with contextlib.redirect_stdout(io.StringIO()) as stream:
                module.main()
            (output/(module_name+".txt")).write_text(stream.getvalue())
        except Exception as exc:
            checker.check(label, False, repr(exc))
            return checker.finish()
        checker.check(label, True)
    local = json.loads((output/"direct_depth_local_test.json").read_text())
    checker.check("complete small selector counts",
                  [local[k] for k in ("tested","shallow","immediate","nontrivial","failures")]
                  == [32768,32700,31844,856,0])
    for name, roots, visited in (("direct_depth_inverse_stress",1022,4804),
                                  ("direct_depth_inverse_stress_large",4086,19218)):
        row = json.loads((output/(name+".json")).read_text())
        checker.check(name+" exact domain and no truncation",
                      [row[k] for k in ("roots","visited","max_inverse_depth","truncated_at_128")]
                      == [roots,visited,16,0] and row["failures"] == [])
    rows = json.loads((output/"depth_price_roundtrip.json").read_text())["rows"]
    pins = json.loads((HERE/"assets/price_roots.json").read_text())
    keys = ("r","e","root","h","source","search_lift","known_convergent_power_exponent")
    checker.check("exact ordinary roots, sources and modular exponent parameters",
                  [{k: row[k] for k in keys} for row in rows] == pins
                  and [row["r"] for row in pins] == expected["price_r"])
    pole = json.loads((output/"depth_price_pole_check.json").read_text())
    checker.check("nine full original-source words",
                  len(pole["records"]) == 9 and pole["total_vertices"] == 186)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
