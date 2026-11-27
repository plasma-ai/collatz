"""Decide the complete pure-run family at the first paired return of four
specified ordinary sources, using the proved bounds J(n),G(n). Check the exact
binary period and inequality ingredients of the infinite power-of-three family.
Run from the repository root with uv run --no-sync python and this file's path.
Default and --quick are identical; normally under a few seconds and 1 GiB.
Dependencies: tools.Checker and the retained source-conditioned inverse helper.
The all-k assertion is proved in prose; finite illustrations do not imply it.
"""
from fractions import Fraction
from importlib.util import spec_from_file_location, module_from_spec
import json
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p/"pyproject.toml").is_file())
BANK_PATH = ROOT/"wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/evidence/util/inverse_bank.py"
spec = spec_from_file_location("source_inverse_bank", BANK_PATH)
if spec is None or spec.loader is None:
    raise RuntimeError("retained inverse implementation unavailable")
bank = module_from_spec(spec)
spec.loader.exec_module(bank)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def source_checks():
    rows = json.loads((HERE/"assets/pure_sources.json").read_text())
    require([r["n"] for r in rows] == [10459, 60507, 92583, 247131], "source domain")
    for expected in rows:
        n = expected["n"]
        word = bank.word_of(n, 7, 3, 1)
        actual = {"n": n, "source_word": "".join(map(str, word)), **bank.direct(n, word)}
        require(actual == expected and actual["paid"] == [], ("pure-run source", n))
    for n, h in [(60507, Fraction(287,243)), (92583, Fraction(251,243)),
                 (247131, Fraction(287,243))]:
        _, g = bank.params(n)
        bound = -(-(2**g*h.numerator)//h.denominator)
        require(3**bank.v3(n) > bound, ("valuation obstruction", n))


def family_checks():
    require(pow(3,32,128) == 1 and pow(3,19,128) == 91, "binary family")
    require(Fraction(287,243) < Fraction(4,3), "height input")
    for k in range(4):
        v = 19 + 32*k
        n = 3**v
        j,g = bank.params(n)
        require(bank.word_of(n,7,3,1) == list(map(int,"1101110")), "literal family prefix")
        require(j < 2*v and 2**g*Fraction(287,243) < Fraction(4,3)*Fraction(9,4)**v
                < 3**v-1, "exact family inequality illustration")


def main():
    evidence_parser(__doc__ or "").parse_args()
    checker = Checker()
    for name, job in [("complete derived-bound pure-run banks", source_checks),
                      ("infinite-family exact arithmetic inputs", family_checks)]:
        try:
            job()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
