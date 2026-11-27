"""Exact author checks of literal returns, conductors and integer clearing.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/literal_returns/evidence/main.py

Default and --quick run all checks, normally within a few seconds. Required
inputs are the adjacent weighted-prime witness and the explicit control words
in util/. Dependencies: standard library, tools.Checker/evidence_parser and
positive_convolution/evidence/util/convolution.py. Failed obligations remain
active under -O. Finite controls do not prove uniform ordinary selection.
"""
import json
import subprocess
import sys
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser


def pinned_witness(root, checks):
    sys.path.insert(0, str(root / "util"))
    import weighted_returns as wr

    data = json.loads((root / "assets/weighted_prime.json").read_text())
    word = tuple(data["source_word"])
    X = wr.literal(word)
    b, p, h, c = (data[key] for key in ("denominator", "prime", "h", "weight"))
    i, j = data["pair"]
    q = 3**h
    checks.check("full source denominator", all(x.denominator == b for x in X) and b == 13*p)
    Ni, Nj = int(b*X[i]), int(b*X[j])
    checks.check("source-only modular weight", 0 < c < q and c == (-q*Nj*pow(Ni-Nj, -1, p)) % p)
    seed = (c*X[i] + (q-c)*X[j])/q
    checks.check("exact weighted seed", seed == Q(data["seed"]))
    x = seed
    values = []
    for exponent in data["transient_word"]:
        values.append(x)
        x, actual = wr.edge(x)
        checks.check("transient valuation", actual == exponent)
    Y = tuple(map(Q, data["target"]))
    f = tuple(data["target_word"])
    checks.check("literal target fixed point", x == Y[0] and wr.literal(f) == Y)
    checks.check("primitive and bounded return", len(set(values + list(Y))) == len(word)
                 and len(set(Y)) == len(f) == 5 and all(0 < y <= max(X) for y in values + list(Y)))
    checks.check("full prime removal", all(y.denominator == 13 for y in Y))
    checks.check("original rank", (len(Y), max(Y)) < (len(word), max(X)))
    result = dict(transient_word=tuple(data["transient_word"]), target=Y)
    wr.inverse_check(seed, X, word, i, j, c, q, result)
    native, _ = wr.integer_clear(b*X[i], b*X[j], h, c, d=b)
    checks.check("native integer output", native.denominator == 1 and native == b*Q(data["cleared"]))
    checks.check("native full integer target", wr.literal(f, 3, b) == tuple(b*y for y in Y))
    # The retained inverse must reject a changed weight; retaining an
    # arbitrary decoration is not enough to recover the original source.
    try:
        wr.inverse_check(seed, X, word, i, j, c+1, q, result)
    except ArithmeticError:
        rejected = True
    else:
        rejected = False
    checks.check("changed inverse weight rejected", rejected)
    found = wr.prime_source_test()
    checks.check("selector reproduces retained witness", any(row["seed"] == seed
                 and row["pair"] == (i, j) and row["weight"] == c
                 and row["target"] == Y for row in found["accepted"]))
    checks.check("declared modular levels", found["first_candidates"] ==
                 [(k, 0) for k in range(1, 9)] + [(9, 12), (10, 41), (11, 104)])


def retained_controls(output, checks):
    # These are products of the subprocesses in this invocation. A failing
    # subprocess already makes the entry point fail; old output cannot pass it.
    graphs = {row["name"]: row for row in json.loads((output / "finite_mean_graph.json").read_text())}
    g = graphs["forcing83"]
    checks.check("noninvariant forcing-83 mean graph", (g["vertices"], g["internal_edges"], g["cycles"]) == (136, 33, []))
    rounded = {row["name"]: row for row in json.loads((output / "tight_returns.json").read_text())}
    expected = {"minus17": {27}, "negative_unit17": {-27}, "forcing83": {403, 951},
                "prime186793_native": {25007723}}
    checks.check("complete rounded control set", len(rounded) == 14)
    for name, row in rounded.items():
        checks.check("rounded returns " + name, {v["seed"] for v in row["outputs"]} == expected.get(name, set()))
    weights = json.loads((output / "weighted_returns.json").read_text())
    expected_counts = {"minus17": 1, "negative_unit17": 1, "five13": 1,
                       "forcing5_high": 1, "forcing59": 2, "forcing83": 2,
                       "prime186793_native": 3}
    checks.check("complete weighted control set", len(weights["controls"]) == 14)
    for row in weights["controls"]:
        checks.check("weighted target coverage " + row["name"],
                     len(row["outputs"]) == expected_counts.get(row["name"], 0))
    least = {row["name"]: row for row in weights["complete_small_controls"]}
    checks.check("complete least-control families", set(least) == {"minus5", "negative_unit5", "five17", "forcing5_low"})
    for name, total in (("minus5", 0), ("negative_unit5", 0), ("five17", 32), ("forcing5_low", 12)):
        checks.check("reduced-weight coverage " + name,
                     sum(least[name]["outcomes"].values()) == total and not least[name]["accepted"])


def main():
    evidence_parser("Check literal return constructions and their exact control scope.").parse_args()
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    checks = Checker()
    with (output / "checks.txt").open("w") as stream:
        for name in ("guard_and_seam", "finite_mean_graph", "tight_returns", "weighted_returns"):
            result = subprocess.run([sys.executable, "-O", str(root / "util" / (name + ".py"))],
                                    stdout=stream, stderr=subprocess.STDOUT, check=False)
            checks.check(name, result.returncode == 0)
    pinned_witness(root, checks)
    retained_controls(output, checks)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
