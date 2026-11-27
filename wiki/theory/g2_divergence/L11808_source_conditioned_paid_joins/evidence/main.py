"""Replay three source-conditioned paid-join classes and their ordinary witnesses.
Checks the affine identity, complete nested ternary congruences, source binary
class, all inverse intermediate integers, actual parity words, positivity and
strict original price on every positive lift (by the least lift and slope).
Run from the repository root with uv run --no-sync python and this file's path.
Default and --quick are identical; normally a few seconds, below 1 GiB.
Dependencies: tools.Checker, assets/joins.json, retained inverse helper.
No acquisition for an unknown original or divergence is asserted.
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


def check_row(row):
    n, t, word = row["n"], row["source_time"], row["output_word"]
    source = bank.word_of(n,t,3,1)
    require("".join(map(str,source)) == row["source_word"], "literal input word")
    odds = sum(source)
    a,b = Fraction(3**odds,2**t), Fraction(bank.carry(source,3),2**t)
    endpoint = a*n+b
    used = 0
    refinements = []
    pivot = None
    for length, bit in enumerate(reversed(word),1):
        a *= 2
        b *= 2
        if bit == "1":
            a /= 3
            b = (b-1)/3
            used += 1
            if used == odds:
                pivot = {"a":str(a),"delta":str(b),"value":int(a*n+b),
                         "L":length,"word":word[-length:]}
            if used > odds:
                j = used-odds
                modulus = 3**j
                aa,bb = a*modulus,b*modulus
                require(aa.denominator == bb.denominator == 1, "ternary coefficient denominator")
                residue = -int(bb)*pow(int(aa),-1,modulus) % modulus
                require(n % modulus == residue, "unchanged source refinement")
                refinements.append({"j":j,"modulus":modulus,"residue":residue})
        value = a*n+b
        require(value.denominator == 1 and value > 0, "positive integral intermediate")
    m = a*n+b
    require(m.denominator == 1 and 0 < m < n and int(m) == row["m"], "literal original price")
    require(len(word) == row["output_time"] and used == row["output_odds"]
            and used-odds == row["extra_odds"], "complete clock and odd counts")
    require(a == Fraction(row["original_slope"]) and b == Fraction(row["original_offset"]), "original affine formula")
    require(a*row["denominator"] == row["combined_numerator_coefficient"]
            and b*row["denominator"] == row["combined_numerator_constant"], "integer numerator")
    require(pivot == row["pivot"], "specified whole-cylinder pivot")
    if "ternary_refinements" in row:
        require(refinements == row["ternary_refinements"], "every retained odd congruence")
    require(refinements[-1]["modulus"] == row["ternary_modulus"]
            and refinements[-1]["residue"] == row["ternary_residue"], "complete ternary condition")
    require(bank.word_of(int(m),len(word),3,1) == list(map(int,word)), "literal output word")
    y = int(m)
    for _ in word:
        y = bank.step(y,3,1)
    require(y == endpoint == row["meet"], "actual common future")
    binary_modulus, binary_residue = 2**t, bank.cylinder(source,3,1)
    require(binary_modulus == row["source_binary_modulus"]
            and binary_residue == row["source_binary_residue"], "binary cylinder")
    ternary_modulus,residue = row["ternary_modulus"],row["ternary_residue"]
    least = binary_residue + binary_modulus*((residue-binary_residue)*
            pow(binary_modulus,-1,ternary_modulus) % ternary_modulus)
    if least == 0:
        least = binary_modulus*ternary_modulus
    require(0 < a < 1 and 0 < a*least+b < least, "strict price on every positive class lift")


def main():
    evidence_parser(__doc__ or "").parse_args()
    checker = Checker()
    rows = json.loads((HERE/"assets/joins.json").read_text())
    checker.check("specified source domain", [r["n"] for r in rows] == [263259,10459,247131])
    for row in rows:
        try:
            check_row(row)
        except Exception as error:
            checker.check(f"source {row['n']} complete paid join",False,str(error))
        else:
            checker.check(f"source {row['n']} complete paid join",True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
