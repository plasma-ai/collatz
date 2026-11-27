"""Check the retained finite identity examples and pure bursts for r=1..200.

Integer/Fraction arithmetic; standard library and tools.Checker only.
Default and --quick have identical coverage. Normally under ten seconds,
well below 1 GiB. No infinite source or all-length classification is tested.
Run from the repository root with uv run --no-sync python -O and this path,
or through the owner's evidence/main.py. No cached success is consumed.
"""

from fractions import Fraction
import json
from pathlib import Path

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def word_data(word):
    a = c = 0
    for i, bit in enumerate(word):
        require(bit in "01", "binary word")
        if bit == "1":
            a += 1
            c = 3*c + 2**i
    return a, c


def full_envelope(start):
    x, best = start, 0
    for t in range(2001):
        d = ((x+1) & -(x+1)).bit_length()-1
        best = max(best, 3*d-2*t)
        if x == 1:
            # Later 1,2 cycles have smaller time penalties.
            return best
        x = step(x)
    raise ArithmeticError("retained positive fixture did not reach one")


def check_fixture(row):
    n, m, u, v = row["n"], row["m"], row["input"], row["output"]
    require(n > 5 and m == (n-5)//2 and n-5 == 2*m and 0 < m < n,
            "integral strict original price")
    require(len(u) == len(v) == row["L"], "word lengths")
    a, cu = word_data(u)
    b, cv = word_data(v)
    require(a == b == row["A"], "equal odd counts")
    require(2*cv == cu+5*3**a-row["cp"]*2**len(u), "affine identity")
    require(max(map(len, u.split("0"))) == row["input_maxrun"],
            "input odd-run bound")
    x, y = n, m
    for bu, bv in zip(u, v):
        require(x & 1 == int(bu) and y & 1 == int(bv), "literal parities")
        x, y = step(x), step(y)
    require((x, y) == (row["x_end"], row["y_end"]), "literal endpoints")
    require(x-2*y == row["cp"], "actual endpoint offset")
    require((full_envelope(n), full_envelope(m)) ==
            (row["input_full_envelope"], row["output_full_envelope"]),
            "complete ordinary envelopes")
    if row.get("pure_burst"):
        require(v == "1"*a+"0"*(len(u)-a), "pure output burst")
        require(3**a < 2**len(u), "retained long burst contracts")


def pure_burst_domain():
    hits = []
    for r in range(1, 201):
        x = Fraction(3)+Fraction(2**(r+1), 3**r)
        a, length = 0, 0
        while a < r:
            if x.numerator & 1:
                x = (3*x+1)/2
                a += 1
            else:
                x /= 2
            length += 1
            require(length <= 10000, "finite rational test exhausted its cap")
        require(x.denominator == 1 and x > 0, "positive integer after r odds")
        while x.numerator % 2 == 0:
            x /= 2
        if x == 5:
            hits.append(r)
    require(hits == [2, 26, 27], "complete stated pure-burst domain")


def run():
    checker = Checker()
    rows = json.loads((Path(__file__).parent/"assets/identity_edges.json").read_text())
    for row in rows:
        try:
            check_fixture(row)
        except Exception as error:
            checker.check("identity_"+str(row["n"]), False, str(error))
        else:
            checker.check("identity_"+str(row["n"]), True)
    try:
        require(len(rows) == 4, "four exact retained fixtures")
        pure_burst_domain()
    except Exception as error:
        checker.check("pure_bursts_1_through_200", False, str(error))
    else:
        checker.check("pure_bursts_1_through_200", True)
    return checker.finish()


if __name__ == "__main__":
    evidence_parser(__doc__ or "").parse_args()
    raise SystemExit(run())
