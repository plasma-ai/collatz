"""Check every dyadic inverse node through the integer boundary for all 30
paired prefixes of one through four blocks. Integer/Fraction arithmetic.
Run from the repository root with uv run --no-sync python and this file's path.
Default and --quick have identical coverage; normally a few seconds, below 1 GiB.
The proof, not an inverse-depth cutoff, handles all later inverse lengths.
Dependencies: Python standard library, tools.Checker, assets/boundaries.json.
"""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def carry(word):
    value = 0
    for i, bit in enumerate(word):
        if bit == "1":
            value = 3 * value + 2**i
    return value


def certificate(code):
    word = "".join("1101110" if e == "0" else "1110110" for e in code)
    t, odds = len(word), word.count("1")
    constant = carry(word)
    height = Fraction(constant, 3**odds)
    require(constant % 2 == 1 and 0 < height < 3, "source carry bounds")
    stack = [(Fraction(constant, 2**t), 0)]
    count = 0
    for length in range(t + 1):
        count += len(stack)
        for b, used in stack:
            alpha = Fraction(2)**(length-t) * Fraction(3)**(odds-used)
            require(b >= 0 and alpha >= 1, (code, length, b, alpha))
            if length == t:
                require(b.denominator == 1, "integer boundary")
                if b == 0:
                    require(alpha == 1, "zero boundary slope")
                elif b <= 2:
                    require(alpha == 3, "small positive boundary slope")
        if length == t:
            break
        following = []
        for b, used in stack:
            following.append((2*b, used))
            odd = (2*b-1)/3
            if odd.denominator % 3:
                following.append((odd, used+1))
        stack = following
    small = sorted([{"b": int(b), "alpha": str(Fraction(3)**(odds-used))}
                    for b, used in stack if b <= 2], key=lambda row: row["b"])
    require(small == [{"b": 0, "alpha": "1"}, {"b": 1, "alpha": "3"},
                      {"b": 2, "alpha": "3"}], "complete small boundary")
    return {"code": code, "t": t, "O": odds, "height_offset": str(height),
            "finite_nodes": count, "integer_boundary_nodes": len(stack),
            "small_boundary": small}


def main():
    evidence_parser(__doc__ or "").parse_args()
    checker = Checker()
    expected = json.loads((HERE/"assets/boundaries.json").read_text())
    try:
        codes = ["".join(bits) for k in range(1, 5) for bits in product("01", repeat=k)]
        require([row["code"] for row in expected] == codes, "exact source domain")
        actual = [certificate(code) for code in codes]
        require(actual == expected, "boundary certificate differs from exact retained data")
    except Exception as error:
        checker.check("all 30 integer-boundary certificates", False, str(error))
    else:
        checker.check("all 30 integer-boundary certificates", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
